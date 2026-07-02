There is an Apache-style access log at /app/access.log.

Parse the log and write a JSON summary report to /app/report.json with these fields:

1. total_requests: the total number of requests (log lines) in the file.
2. status_counts: an object with the counts of requests for HTTP status codes
   "200", "404", and "500" (use 0 for any that don't appear in the log).
3. top_ips: an array of the top 3 client IPs by request count, sorted from most
   to least requests, each entry an object with "ip" and "count".

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. total_requests in the report equals the number of requests in the log.
3. status_counts in the report equals the actual counts of 200/404/500 status codes in the log.
4. top_ips in the report equals the top 3 IPs by request count, in descending order.