cash, q, mid = -199784, 2, 99800
equity = cash + q*mid
assert equity == -184

# 持仓变化、成交价、下一刻中间价、手续费
events = [(-1, 99810, 99840, 1), (0, None, 99800, 0)]
out = []
for dq, price, nxt, fee in events:
    carry = q*(nxt-mid)
    markout = dq*(nxt-price) if dq else 0
    if dq:
        cash -= dq*price + fee
    q += dq
    mid = nxt
    equity += carry + markout - fee
    assert equity == cash + q*mid
    out.append((carry, markout, equity))

assert out == [(80, -30, -135), (-40, 0, -175)]
print(out)
