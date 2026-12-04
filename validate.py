import sqlite3
from config import ZIP_CODES, ZIP_NAMES, DATABASE



def run():
    conn = sqlite3.connect(DATABASE)        
    problems = 0    
    print("Row count check:")
    for zip_code in ZIP_CODES:
        result = conn.execute("SELECT COUNT(*) FROM redfin WHERE zip_code = ?", (zip_code,)).fetchone()
        count = result[0]
        if count == 0:
            print(f"{zip_code}:Missing")
            problems += 1
        else:
            print(f"{zip_code}: OK ({count} rows)")
    
    latest = conn.execute("SELECT MAX(period_start) FROM redfin").fetchone()[0]
    
    print("Newest month check:")
    for zip_code in ZIP_CODES:
        result = conn.execute("SELECT MAX(period_start) FROM redfin WHERE zip_code = ?", (zip_code,)).fetchone()
        max_date = result[0]
        if max_date != latest:
            print(f"{zip_code}: BEHIND {max_date}")
            problems += 1
        else:
            print(f"{zip_code}: OK {max_date}")
   

    print("Neighborhood name check:")
    for zip_code in ZIP_CODES:
        if zip_code in ZIP_NAMES:
            print(f"{zip_code}: OK ({ZIP_NAMES[zip_code]})")
        else:
            print(f"{zip_code}: MISSING NAME")
            problems += 1

    conn.close()
    return problems == 0

if __name__ == "__main__":
    run()