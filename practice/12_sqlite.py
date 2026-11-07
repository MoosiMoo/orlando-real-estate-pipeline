import sqlite3

conn = sqlite3.connect("data/pratice.db")

conn.execute("CREATE TABLE IF NOT EXISTS homes (zip_code TEXT, price REAL)")
conn.execute("DELETE FROM homes")
conn.execute("INSERT INTO homes VALUES ('32765', 450000)")
conn.execute("INSERT INTO homes VALUES ('32827', 715000)")
conn.execute("INSERT INTO homes VALUES ('32765', 510000)")
conn.commit()

rows = conn.execute("SELECT * FROM homes WHERE zip_code = '32765'").fetchall()
print(rows)
count = conn.execute("SELECT COUNT(*) FROM homes WHERE zip_code = '32765'").fetchone()
print(count[0])

conn.close()