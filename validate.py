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
conn.close()