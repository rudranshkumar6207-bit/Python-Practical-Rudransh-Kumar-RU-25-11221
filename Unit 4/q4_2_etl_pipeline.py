# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 4
# Question Number: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

SAMPLE_ROWS = [
    ["ID", "Name", "Branch", "Score", "Status"],
    ["S01", "Aarav", "CSE", "88", "Pass"],
    ["S02", "Bhavna", "ECE", "74", "Pass"],
    ["S03", "Chirag", "CSE", "92", "Pass"],
    ["S04", "Divya", "ME", "61", "Pass"],
    ["S05", "Eshan", "ECE", "45", "Fail"],
    ["S06", "Farah", "CSE", "79", "Pass"],
    ["S07", "Gaurav", "ME", "83", "Pass"],
    ["S08", "Hina", "ECE", "91", "Pass"],
    ["S09", "Ishaan", "CSE", "58", "Pass"],
    ["S10", "Jiya", "ME", "39", "Fail"],
]


def main():
    with open("students.csv", "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(SAMPLE_ROWS)

    records = []
    by_branch = defaultdict(list)
    with open("students.csv", "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            row["Score"] = int(row["Score"])
            records.append(row)
            by_branch[row["Branch"]].append(row["Score"])

    stats = {
        branch: {
            "count": len(scores),
            "mean": round(sum(scores) / len(scores), 2),
            "min": min(scores),
            "max": max(scores),
        }
        for branch, scores in by_branch.items()
    }

    filtered = [r for r in records if r["Score"] >= 70]

    # Export JSON
    with open("students_output.json", "w", encoding="utf-8") as f:
        json.dump({"stats": stats, "filtered_records": filtered}, f, indent=2)

    # Export XML
    root = ET.Element("Students")
    for r in filtered:
        stu = ET.SubElement(root, "Student", id=r["ID"])
        for k in ("Name", "Branch", "Score", "Status"):
            child = ET.SubElement(stu, k)
            child.text = str(r[k])
    ET.ElementTree(root).write("students_output.xml", encoding="utf-8", xml_declaration=True)

    # Export HTML
    rows_html = "".join(
        f"<tr><td>{r['ID']}</td><td>{r['Name']}</td><td>{r['Branch']}</td><td>{r['Score']}</td><td>{r['Status']}</td></tr>"
        for r in filtered
    )
    html = f"""<!DOCTYPE html>
<html>
<head><title>Student ETL Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 20px; }}
  table {{ border-collapse: collapse; width: 60%; }}
  th, td {{ border: 1px solid #ccc; padding: 8px; text-align: left; }}
  th {{ background-color: #2c3e50; color: white; }}
</style></head>
<body>
  <h2>Filtered Student Records (Score >= 70)</h2>
  <table><tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>{rows_html}</table>
</body></html>"""
    with open("students_report.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("Branch Summary Stats:", json.dumps(stats, indent=2))
    print("Exported: students.csv, students_output.json, students_output.xml, students_report.html")


if __name__ == "__main__":
    main()