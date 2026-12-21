# Name: ____________________
# Roll Number: ____________________
# Unit: 4 | Question: 4.2
# Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import json
import statistics
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

records = [
    ["ID", "Name", "Branch", "Score", "Status"],
    [1, "Aarav", "CSE", 88, "Active"],
    [2, "Diya", "ECE", 76, "Active"],
    [3, "Kabir", "CSE", 92, "Active"],
    [4, "Meera", "IT", 67, "Inactive"],
    [5, "Rohan", "ECE", 81, "Active"],
    [6, "Anaya", "IT", 95, "Active"],
    [7, "Vivaan", "CSE", 73, "Active"],
    [8, "Ira", "ECE", 59, "Inactive"],
    [9, "Arjun", "IT", 84, "Active"],
    [10, "Sara", "CSE", 90, "Active"]
]

with open("students.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(records)

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    data = list(reader)

for row in data:
    row["ID"] = int(row["ID"])
    row["Score"] = float(row["Score"])

threshold = float(input("Enter minimum score threshold (0-100): "))
filtered = [row for row in data if row["Score"] >= threshold]

scores = [row["Score"] for row in data]
groups = defaultdict(list)
for row in data:
    groups[row["Branch"]].append(row["Score"])

print("\nSummary statistics")
print("Mean score:", round(statistics.mean(scores), 2))
print("Minimum score:", min(scores))
print("Maximum score:", max(scores))
print("Total records:", len(data))
for branch, values in groups.items():
    print(f"{branch}: count={len(values)}, mean={statistics.mean(values):.2f}, min={min(values)}, max={max(values)}")

with open("cleaned_students.json", "w", encoding="utf-8") as file:
    json.dump(filtered, file, indent=4)

root = ET.Element("Students")
for row in filtered:
    student = ET.SubElement(root, "Student")
    for key, value in row.items():
        ET.SubElement(student, key).text = str(value)
ET.indent(root, space="  ")
ET.ElementTree(root).write("cleaned_students.xml", encoding="utf-8", xml_declaration=True)

html = """<!DOCTYPE html>
<html><head><title>Student Score Report</title>
<style>body{font-family:Arial;margin:30px}table{border-collapse:collapse;width:80%}
th,td{border:1px solid #777;padding:9px;text-align:left}
th{background:#23456b;color:white}tr:nth-child(even){background:#eeeeee}</style>
</head><body><h2>Filtered Student Score Report</h2><table>
<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th><th>Status</th></tr>
"""
for row in filtered:
    html += "<tr>" + "".join(f"<td>{escape(str(row[k]))}</td>" for k in ["ID", "Name", "Branch", "Score", "Status"]) + "</tr>\n"
html += "</table></body></html>"

with open("student_report.html", "w", encoding="utf-8") as file:
    file.write(html)

print(f"\nExported {len(filtered)} records to JSON, XML and HTML files.")
