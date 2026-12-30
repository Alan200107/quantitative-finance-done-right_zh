import sqlite3
from statistics import mean, pstdev

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE decision(id INTEGER PRIMARY KEY, asset TEXT, cutoff TEXT);
CREATE TABLE report(asset TEXT, ver INTEGER NOT NULL, released TEXT, received TEXT, value,
                    PRIMARY KEY(asset, ver));
INSERT INTO decision VALUES
    (1,'A','04201600'),(2,'A','04211600'),
    (3,'A','05101003'),(4,'A','05101600');
INSERT INTO report VALUES
    ('A','1','04201800','04201805',7),
    ('A','2','05101000','05101005',9);
""")
def visible():
    return db.execute("""
        WITH ranked AS (
          SELECT d.id, r.value, ROW_NUMBER() OVER (
            PARTITION BY d.id ORDER BY r.ver DESC
          ) AS rn
          FROM decision d LEFT JOIN report r
          ON d.asset=r.asset AND r.released<d.cutoff
             AND r.received<d.cutoff
        )
        SELECT id, value FROM ranked WHERE rn=1 ORDER BY id
    """).fetchall()

history = [(1, None), (2, 7), (3, 7)]
assert visible() == history + [(4, 9)]
db.execute("UPDATE report SET value=900 WHERE ver=2")
assert visible() == history + [(4, 900)]
print(visible())
# 即使输入的是字符串，版本 10 也应排在版本 2 前面。
db.execute("INSERT INTO report VALUES ('A','10','05101100','05101105',12)")
assert visible() == history + [(4, 12)]
db.close()

# 每日开盘为偶数时点，收盘为下一个奇数。
def mature(cutoff):
    return [t for t in range(1, 136) if 2*(t+6) < cutoff]

assert mature(200)[-1] == 93
train, ready, final = (mature(2*d+1) for d in (100, 120, 135))
assert [train[-1], ready[-1], final[-1]] == [94, 114, 129]
y = {t: 1 if t <= 80 else -1 for t in final}
val = [t for t in ready if t >= 100]
def predict(labels, known, window):
    dates = known if window == "all" else known[-window:]
    return mean(labels[t] for t in dates)

pred = {n: predict(y, train, n) for n in (20, "all")}
loss = {n: mean((p-y[t])**2 for t in val) for n, p in pred.items()}
window = min(loss, key=loss.get)
frozen = predict(y, ready, window)  # 第 120 日重训
test = [t for t in final if 120 <= t <= 129]
assert window == 20 and frozen == -1 and len(test) == 10
assert mean((frozen-y[t])**2 for t in test) == 0
print(pred, loss, frozen)

def z(xs):
    return (2-mean(xs))/pstdev(xs)

a, b = [0, 2, 100], [0, 2, -100]
assert z(a[:2]) == z(b[:2]) == 1
assert z(a) < 0 < z(b)  # 故意引入未来值，确认会翻转
