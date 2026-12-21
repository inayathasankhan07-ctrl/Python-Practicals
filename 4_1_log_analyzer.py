# Name: ____________________
# Roll Number: ____________________
# Unit: 4 | Question: 4.1
# Multi-File Log Analyzer & Report Generator

from datetime import datetime
from collections import Counter
import re

sample_logs = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login completed",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Request processed successfully",
    "2026-12-01 09:25:00 INFO User logout completed",
    "2026-12-01 09:30:00 WARNING CPU usage is high",
    "2026-12-01 09:35:00 ERROR File not found",
    "2026-12-01 09:40:00 INFO Backup started",
    "2026-12-01 09:45:00 INFO Backup completed",
    "2026-12-01 09:50:00 WARNING Disk space is low",
    "2026-12-01 09:55:00 INFO New user registered",
    "2026-12-01 10:00:00 ERROR Network timeout occurred",
    "2026-12-01 10:05:00 INFO Server health check passed",
    "2026-12-01 10:10:00 INFO Request processed successfully",
    "2026-12-01 10:15:00 WARNING Multiple login attempts",
    "2026-12-01 10:20:00 ERROR Authentication failed",
    "2026-12-01 10:25:00 INFO Service restarted",
    "2026-12-01 10:30:00 INFO Server running normally",
    "2026-12-01 10:35:00 WARNING Response time increased"
]

with open("server.log", "w", encoding="utf-8") as file:
    file.write("\n".join(sample_logs) + "\n")

with open("server.log", "r", encoding="utf-8") as file:
    lines = file.readlines()

severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    for level in severity:
        if f" {level} " in line:
            severity[level] += 1
    message = re.sub(r"^\S+\s+\S+\s+\w+\s+", "", line)
    all_words.extend(re.findall(r"\b[a-zA-Z]+\b", message.lower()))

word_counts = Counter(all_words)
report = [
    "SERVER LOG ANALYSIS REPORT",
    "=" * 35,
    f"Total lines: {len(lines)}",
    f"Total words: {len(all_words)}",
    f"Total characters: {sum(len(line) for line in lines)}",
    "",
    "Severity counts:"
]
for level, count in severity.items():
    report.append(f"{level}: {count}")

report.extend(["", "Top 5 frequent words:"])
for word, count in word_counts.most_common(5):
    report.append(f"{word}: {count}")

with open("report.txt", "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open("audit.txt", "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now():%Y-%m-%d %H:%M:%S}\n")

print("\n".join(report))
print("\nCreated server.log, report.txt and updated audit.txt")
