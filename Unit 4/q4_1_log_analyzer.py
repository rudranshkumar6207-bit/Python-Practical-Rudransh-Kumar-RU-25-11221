# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import re

SAMPLE_LOGS = [
    "2026-12-01 09:00:01 INFO Server started successfully",
    "2026-12-01 09:02:14 INFO Database connection established",
    "2026-12-01 09:05:22 WARNING High memory usage detected",
    "2026-12-01 09:07:45 INFO User admin logged in",
    "2026-12-01 09:10:12 ERROR Failed to load configuration file",
    "2026-12-01 09:12:30 INFO Request processed successfully",
    "2026-12-01 09:15:00 WARNING Disk space running low on volume",
    "2026-12-01 09:18:19 INFO Cache refreshed",
    "2026-12-01 09:20:44 ERROR Database timeout occurred",
    "2026-12-01 09:22:10 INFO Retry connection successful",
    "2026-12-01 09:25:05 INFO User guest logged in",
    "2026-12-01 09:28:33 WARNING Slow API response detected",
    "2026-12-01 09:30:11 INFO Scheduled backup completed",
    "2026-12-01 09:33:49 ERROR Payment gateway unreachable",
    "2026-12-01 09:36:02 INFO User admin logged out",
    "2026-12-01 09:40:18 WARNING CPU usage spiked above threshold",
    "2026-12-01 09:42:55 INFO Health check passed",
    "2026-12-01 09:45:20 INFO Session cleanup completed",
    "2026-12-01 09:48:09 ERROR Unexpected null value in request",
    "2026-12-01 09:50:00 INFO Server shutdown initiated cleanly",
]


def main():
    with open("server.log", "w", encoding="utf-8") as f:
        f.write("\n".join(SAMPLE_LOGS) + "\n")

    with open("server.log", "r", encoding="utf-8") as f:
        content = f.read()

    lines = content.splitlines()
    words = content.split()
    chars = len(content)

    severity = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    for line in lines:
        for level in severity:
            if f" {level} " in line:
                severity[level] += 1

    clean_words = [w.lower() for w in re.findall(r"[A-Za-z]+", content) if w.lower() not in {"info", "warning", "error"}]
    top_5 = Counter(clean_words).most_common(5)

    report = [
        "=== Server Log Analysis Report ===",
        f"Total Lines      : {len(lines)}",
        f"Total Words      : {len(words)}",
        f"Total Characters : {chars}",
        f"Severity Counts  : INFO={severity['INFO']}, WARNING={severity['WARNING']}, ERROR={severity['ERROR']}",
        "Top 5 Frequent Words:",
    ]
    for word, count in top_5:
        report.append(f"  - {word}: {count}")

    report_text = "\n".join(report) + "\n"
    with open("report.txt", "w", encoding="utf-8") as f:
        f.write(report_text)

    with open("audit.txt", "a", encoding="utf-8") as f:
        f.write(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Analyzed server.log -> wrote report.txt\n")

    print(report_text)
    print("Files generated: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()