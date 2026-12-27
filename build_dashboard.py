import sqlite3
from config import DATABASE
import os


LABEL_COLORS = {
    "Hot": "#c0392b",
    "Warm": "#e67e22",
    "Cool": "#2980b9",
    "Cold": "#7f8c8d",
}

def run():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    scores = conn.execute("SELECT * FROM scores ORDER BY temperature DESC").fetchall()
    conn.close()

    rows_html = ""
    for row in scores:
        color = LABEL_COLORS[row["label"]]
        rows_html += f"<tr><td>{row['neighborhood']}</td><td>{row['zip_code']}</td><td>{row['temperature']:.0f}</td><td>{row['days_on_market']:.0f}</td><td style='color: {color}; font-weight: bold;'>{row['label']}</td><td>{row['market_type']}</td></tr>\n"

    as_of = scores[0]["as_of"]

    page = f"""<!DOCTYPE html>
<html>
<head>
<title>Orlando Market Dashboard</title>
<style>
body {{ font-family: Arial, sans-serif; margin: 40px; }}
table {{ border-collapse: collapse; }}
th, td {{ border: 1px solid #ccc; padding: 8px 14px; text-align: left; }}
th {{ background: #f2f2f2; }}
</style>
</head>
<body>
<h1>Orlando Market Dashboard</h1>
<p>Data through {as_of}</p>
<table>
<tr><th>Neighborhood</th><th>Zip</th><th>Temp</th><th>Days on Market</th><th>Label</th><th>Market</th></tr>
{rows_html}
</table>
</body>
</html>
"""
    os.makedirs("outputs", exist_ok=True)
    
    with open("outputs/dashboard.html", "w") as file:
        file.write(page)

    print("Dashboard written to outputs/dashboard.html")

if __name__ == "__main__":
    run()