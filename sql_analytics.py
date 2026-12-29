import sqlite3

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE events (user_id INT, day TEXT)")
conn.executemany("INSERT INTO events VALUES (?, ?)", [(1, "2026-12-29"), (2, "2026-12-29"), (1, "2026-12-29"), (3, "2026-12-30"), (1, "2026-12-30")])
for day, dau in conn.execute("SELECT day, COUNT(DISTINCT user_id) FROM events GROUP BY day ORDER BY day"):
    print(day, "DAU:", dau)
