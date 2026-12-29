import sqlite3

db = sqlite3.connect(":memory:")
db.executescript("""
CREATE TABLE decisions (
    id INTEGER PRIMARY KEY, asset TEXT, metric TEXT, period TEXT, cutoff TEXT
);
CREATE TABLE reports (
    asset TEXT, metric TEXT, period TEXT, version INTEGER,
    released TEXT, received TEXT, value REAL,
    PRIMARY KEY (asset, metric, period, version)
);
""")
key = ("A", "profit", "0331")
times = ["04201600", "04211805", "04211600", "05101600"]
decisions = [(i, *key, t) for i, t in enumerate(times)]
reports = [
    (*key, 1, "04201800", "04201805", 7),
    (*key, 2, "05101000", "05101005", 9),
    ("B", "profit", "0331", 1, "04100900", "04100901", 88),
]
db.executemany("INSERT INTO decisions VALUES (?, ?, ?, ?, ?)", decisions)
query = """
WITH ranked AS (
    SELECT d.id, r.version, r.value,
           ROW_NUMBER() OVER (
               PARTITION BY d.id ORDER BY r.version DESC
           ) AS rn
    FROM decisions AS d LEFT JOIN reports AS r
      ON r.asset = d.asset AND r.metric = d.metric AND r.period = d.period
     AND r.released < d.cutoff AND r.received < d.cutoff
)
SELECT id, version, value FROM ranked WHERE rn = 1 ORDER BY id
"""

def run(rows):
    db.execute("DELETE FROM reports")
    db.executemany("INSERT INTO reports VALUES (?, ?, ?, ?, ?, ?, ?)", rows)
    actual = list(db.execute(query))
    expected = []
    for d in decisions:
        visible = [(r[3], r[6]) for r in rows
                   if r[:3] == d[1:4] and max(r[4], r[5]) < d[4]]
        expected.append((d[0], *max(visible, default=(None, None))))
    assert actual == expected
    return actual

before = run(reports)
after = run([r[:-1]+(900,) if r[3] == 2 else r for r in reports])
assert [row[2] for row in before] == [None, 7, 7, 9]
assert before[:3] == after[:3] and after[3][2] == 900
late = run([r[:5]+("04211805", r[6]) if r[:4] == (*key, 1) else r for r in reports])
assert late[1][2] is None and late[2][2] is None
print(before)
db.close()
