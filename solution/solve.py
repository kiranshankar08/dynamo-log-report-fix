import json
import re
from collections import Counter

ip_counter = Counter()
status_counter = Counter()
total = 0

log_pattern = re.compile(
    r'(\S+) - - \[.*?\] "\S+ \S+ HTTP/\d\.\d" (\d{3})'
)

with open("/app/access.log") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue

        total += 1

        match = log_pattern.search(line)
        if match:
            ip = match.group(1)
            status = match.group(2)

            ip_counter[ip] += 1
            status_counter[status] += 1

report = {
    "total_requests": total,
    "status_counts": {
        "200": status_counter.get("200", 0),
        "404": status_counter.get("404", 0),
        "500": status_counter.get("500", 0),
    },
    "top_ips": [
        {"ip": ip, "count": count}
        for ip, count in ip_counter.most_common(3)
    ]
}

with open("/app/report.json", "w") as out:
    json.dump(report, out)
    out.flush()