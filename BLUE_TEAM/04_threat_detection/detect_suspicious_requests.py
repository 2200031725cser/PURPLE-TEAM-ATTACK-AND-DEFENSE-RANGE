import re
import sys
from collections import Counter, defaultdict
from urllib.parse import urlsplit

log_file = sys.argv[1] if len(sys.argv) > 1 else \
    "BLUE_TEAM/03_log_monitoring/nginx_access_after_tests.log"

pattern = re.compile(
    r'^(\S+) \S+ \S+ \[[^\]]+\] "([A-Z]+) (\S+) [^"]+" (\d{3})'
)

suspicious_paths = [
    (re.compile(r'(^|/)\.env(?:$|[./])', re.I), "Sensitive .env file access"),
    (re.compile(r'\.bak(?:$|/)', re.I), "Backup file access"),
    (re.compile(r'(^|/)admin(?:$|/)', re.I), "Administrative path probe"),
    (re.compile(r'(^|/)backup(?:$|/)', re.I), "Backup directory probe"),
]

status_counts = Counter()
client_errors = Counter()
detections = []
total = 0

with open(log_file, "r", encoding="utf-8", errors="replace") as file:
    for line in file:
        match = pattern.search(line)
        if not match:
            continue

        ip, method, raw_path, status = match.groups()
        status = int(status)
        path = urlsplit(raw_path).path

        total += 1
        status_counts[status] += 1

        if status in (403, 404):
            client_errors[ip] += 1

        for rule, description in suspicious_paths:
            if rule.search(path):
                detections.append(
                    (ip, method, path, status, description)
                )

print("BLUE TEAM - AUTOMATED THREAT DETECTION")
print("=" * 65)
print("Log file:", log_file)
print("Total parsed requests:", total)

print("\nHTTP STATUS SUMMARY")
for status, count in sorted(status_counts.items()):
    print(f"HTTP {status}: {count}")

print("\nSUSPICIOUS REQUESTS")
if detections:
    for ip, method, path, status, description in detections:
        print(f"[ALERT] {ip} | {method} {path} | HTTP {status}")
        print("        Detection:", description)
else:
    print("No suspicious path patterns detected.")

print("\nCLIENT ERROR ACTIVITY")
for ip, count in sorted(client_errors.items()):
    print(f"{ip}: {count} responses with HTTP 403/404")
    if count >= 3:
        print("  [NOTICE] Multiple forbidden or not-found responses.")
        print("  Review the requests; this may indicate reconnaissance.")

print("\nDetection completed.")
