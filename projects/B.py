"""项目 B · 在同一条订单流上回放做市报价。

运行 python3 projects/B.py，报告与逐笔账本写到当前目录的 results_B/。
可用 --seed 2027 --events 2000 更换种子和事件数。仅依赖标准库。
所有价格与现金内部以厘计，1000 厘 = 1 元。每笔一股，成交方位由客户视角描述。
"""
import argparse
import csv
from dataclasses import asdict, dataclass
from pathlib import Path
from random import Random

FEE = 1
EXIT_HALF = 10
START = 100_000


@dataclass(frozen=True)
class Policy:
    name: str
    half: int   # 半价差（厘）
    skew: int   # 每多一股，报价中心下移几厘
    limit: int  # 双向库存绝对上限


POLICIES = [
    Policy("fixed", 10, 0, 6),
    Policy("wide", 20, 0, 6),
    Policy("skew", 10, 1, 6),
    Policy("skew_tight", 10, 1, 3),
]
SCENARIOS = {"quiet": 0.03, "base": 0.20, "stress": 0.45}


@dataclass(frozen=True)
class Event:
    event: int
    side: int           # 客户买 +1，客户卖 -1
    type_u: float       # 小于场景阈值时，模拟中判为知情者
    fill_u: float       # 各策略共用同一次均匀抽样


def generate(seed, count):
    rng = Random(seed)
    return [Event(t, rng.choice((-1, 1)), rng.random(), rng.random())
            for t in range(1, count+1)]


def quote(policy, mid, inventory):
    """策略只看到当前中间价及库存。None 表示该侧受限制，不能成交。"""
    shift = max(-5, min(5, policy.skew*inventory))
    center = mid-shift
    bid = center-policy.half if inventory < policy.limit else None
    ask = center+policy.half if inventory > -policy.limit else None
    return bid, ask


def probability(informed, distance):
    """人为指定的成交曲线。报价越远，普通客户流失得越快。"""
    base, slope = (0.9, 80) if informed else (0.15, 20)
    return min(1.0, max(0.0, base*(1-(distance-10)/slope)))


def replay(events, scenario, policy, fee=FEE):
    threshold = SCENARIOS[scenario]
    cash = inventory = peak = drawdown = max_abs = 0
    fills = informed_fills = blocked = markout = carry = 0
    mid = START
    ledger = []
    for e in events:
        bid, ask = quote(policy, mid, inventory)
        # 当前报价已冻结，才揭示客户方向、成交与下一刻中间价。
        informed = e.type_u < threshold
        price = ask if e.side == 1 else bid
        enabled = price is not None
        prob = probability(informed, e.side*(price-mid)) if enabled else 0.0
        executed = e.fill_u < prob
        dq = -e.side if executed else 0
        movement = 40*e.side if informed else 0
        next_mid = mid+movement
        old_equity = cash + inventory*mid
        holding_pnl = inventory*movement
        fill_pnl = dq*(next_mid-price) if executed else 0
        cost = fee if executed else 0
        if executed:
            cash -= dq*price + cost
        inventory += dq
        equity = cash + inventory*next_mid
        assert abs(inventory) <= policy.limit
        assert equity-old_equity == holding_pnl+fill_pnl-cost
        fills += executed
        informed_fills += executed and informed
        blocked += not enabled
        markout += fill_pnl
        carry += holding_pnl
        max_abs = max(max_abs, abs(inventory))
        peak = max(peak, equity)
        drawdown = max(drawdown, peak-equity)
        ledger.append(dict(scenario=scenario, policy=policy.name, event=e.event,
                           mid=mid, bid=bid, ask=ask, side=e.side, informed=int(informed),
                           p_fill=round(prob, 6), dq=dq, fill_price=price if executed else None,
                           fee=cost, mid_after=next_mid, inventory=inventory, cash=cash,
                           carry=holding_pnl, markout=fill_pnl, equity=equity))
        mid = next_mid

    # 最终按中间价向不利方向跨半价差平仓，每股再收一次手续费。
    terminal_dq = -inventory
    close_price = mid + (EXIT_HALF if terminal_dq > 0 else -EXIT_HALF)
    close_cost = abs(inventory)*(EXIT_HALF+fee)
    cash -= terminal_dq*close_price + abs(terminal_dq)*fee
    assert cash == carry + markout - fills*fee - close_cost
    ledger.append(dict(scenario=scenario, policy=policy.name, event="close",
                       mid=mid, bid=None, ask=None, side=None, informed=None, p_fill=None,
                       dq=terminal_dq, fill_price=close_price if terminal_dq else None,
                       fee=abs(terminal_dq)*fee, mid_after=mid, inventory=0, cash=cash,
                       carry=0, markout=-abs(terminal_dq)*EXIT_HALF, equity=cash))
    summary = dict(scenario=scenario, policy=policy.name, half=policy.half,
                   skew=policy.skew, limit=policy.limit, events=len(events),
                   fills=fills, blocked=blocked, fill_rate=fills/len(events),
                   informed_share=informed_fills/fills if fills else None,
                   mean_markout=markout/fills if fills else None,
                   max_abs_inventory=max_abs, max_drawdown=max(drawdown, peak-cash),
                   gross_markout=markout, old_inventory_pnl=carry,
                   trading_fees=fee*fills, close_cost=close_cost, net=cash)
    return summary, ledger


def check():
    # 已知客户买一股，随后中间价涨 40 厘。卖单本身亏 30，再付进出费用和强平价差。
    one = [Event(1, 1, 0.1, 0.0)]
    result, rows = replay(one, "base", POLICIES[0])
    assert rows[0]["cash"] == START+10-FEE and rows[0]["inventory"] == -1
    assert result["gross_markout"] == -30 and result["net"] == -42
    assert rows[-1]["inventory"] == 0 and rows[-1]["cash"] == -42
    # 连续单方向冲击，库存到上限后阻断新增风险，反向单仍能减仓。
    for sign in (-1, 1):
        events = [Event(i, sign, 1.0, 0.0) for i in range(1, 6)]
        events.append(Event(6, -sign, 1.0, 0.0))
        result, rows = replay(events, "base", POLICIES[-1])
        assert result["blocked"] == 2 and result["max_abs_inventory"] == 3
        assert rows[-2]["inventory"] == -2*sign
        zero_fee, _ = replay(events, "base", POLICIES[-1], 0)
        assert zero_fee["net"]-result["net"] == (4+2)*FEE
    no_fill, _ = replay([Event(1, 1, 0.9, 0.99)], "base", POLICIES[0])
    assert no_fill["net"] == 0 and no_fill["mean_markout"] is None
    assert generate(77, 10) == generate(77, 10)


def save(path, rows):
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def report(seed, n, table):
    intro = f"""# 做市报价复盘 · 模拟订单流

固定种子 {seed}，每个场景 {n} 个事件。各方案共用客户方向、类型抽样和成交抽样。
下表金额单位为厘，每股手续费 {FEE} 厘，最终平仓每股另跨 {EXIT_HALF} 厘半价差。
回撤按现金加库存市值的累计损益计算，以零为初始峰值，包含最终平仓。

| 场景 | 方案 | 成交率 | 成交中知情占比 | 单笔成交后损益（费前） | 库存峰值 | 最大回撤 | 净损益 |
|---|---|---:|---:|---:|---:|---:|---:|"""
    lines = [intro]
    index = {}
    for r in table:
        index[r["scenario"], r["policy"]] = r
        share = "无成交" if not r["fills"] else f"{r['informed_share']:.1%}"
        unit = "无成交" if not r["fills"] else f"{r['mean_markout']:.2f}"
        lines.append(f"| {r['scenario']} | {r['policy']} | {r['fill_rate']:.1%} | {share} "
                     f"| {unit} | {r['max_abs_inventory']} | {r['max_drawdown']} | {r['net']} |")
    base, tight = index["base", "fixed"], index["base", "skew_tight"]
    lines.append(f"""
## 评审意见

基准场景下，收紧库存的偏移方案相对固定报价，库存峰值从 {base['max_abs_inventory']} 到 {tight['max_abs_inventory']} 股，
最大回撤从 {base['max_drawdown']} 到 {tight['max_drawdown']} 厘，净损益差为 {tight['net']-base['net']:+d} 厘。
比较 fixed 与 skew 可单独检验报价偏移，再比较 skew 与 skew_tight 才能分离限额变化。
wide 只改变半价差。请同时检查成交率和成交中的知情比例，少成交也可能减少总亏损。

先保留库存硬限额。仅凭这一次回放无法支持实盘采用。下一步在未见过的种子上配对复测，
并用实际订单分层校验成交机制，观察风险缓解是否以明显降低成交为代价。

## 复核路径

- events.csv 记录外生事件。客户买卖等概率。quiet、base、stress 中知情者概率各为 3%、20%、45%。
  知情客户到达后中间价沿其交易方向变动 40 厘，普通客户到达后不动，无论是否成交。
- ledger.csv 用客户方向 side 和做市商持仓变动 dq 区分双方。正库存时偏移方案降低双边报价。
  每个事件先报价，再揭示客户。距离中间价 10 厘时，知情者和普通客户的成交概率分别为 90%、15%。
  因此 base 下未触发限额的固定报价，理论成交率 30%，成交后知情概率 60%，单笔费前期望损益 −14 厘。
- summary.csv 里，净损益等于原库存盯市损益加新成交盯市损益，减交易手续费和最终平仓成本。
  close 行单独记录强平，未计入日常成交率。未成交时单笔统计留空。
- 报价与成交概率的关系为人为设定。客户方向、价格变化和到达时机不受策略影响，未模拟排队、延迟、融资或价格冲击。
  模拟器可见的知情标签仅作事后诊断，报价函数不能使用这个标签。
""")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2027)
    parser.add_argument("--events", type=int, default=2000)
    args = parser.parse_args()
    if args.events <= 0:
        parser.error("事件数必须为正")
    check()
    out = Path("results_B")
    out.mkdir(exist_ok=True)
    events = generate(args.seed, args.events)
    save(out/"events.csv", [asdict(e) for e in events])
    summary = []
    with (out/"ledger.csv").open("w", newline="", encoding="utf-8") as f:
        writer = None
        for scenario in SCENARIOS:
            for policy in POLICIES:
                result, rows = replay(events, scenario, policy)
                summary.append(result)
                if writer is None:
                    writer = csv.DictWriter(f, fieldnames=list(rows[0]))
                    writer.writeheader()
                writer.writerows(rows)
    save(out/"summary.csv", summary)
    (out/"decision.md").write_text(report(args.seed, args.events, summary), encoding="utf-8")
    print("复核通过。请查看", out/"decision.md")


if __name__ == "__main__":
    main()
