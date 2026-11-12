import sqlite3
from config import ZIP_CODES, DATABASE

conn = sqlite3.connect(DATABASE)


for zip_code in ZIP_CODES:
    result = conn.execute("SELECT COUNT(*) FROM redfin WHERE zip_code = ?", (zip_code,)).fetchone()
    count = result[0]
    if count == 0:
        print(f"{zip_code}:Missing")
    else:
        print(f"{zip_code}: OK ({count} rows)")

latest = conn.execute("SELECT MAX(period_start) FROM redfin").fetchone()[0]

for zip_code in ZIP_CODES:
    result = conn.execute("SELECT MAX(period_start) FROM redfin WHERE zip_code = ?", (zip_code,)).fetchone()
    max_date = result[0]
    if max_date != latest:
        print(f"{zip_code}: BEHIND {max_date}")
    else:
        print(f"{zip_code}: OK {max_date}")

conn.close()
