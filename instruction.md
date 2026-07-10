There is an Apache-style access log at /app/access.log. Parse it and write a
summary report to /app/report.json.

Each line of the log follows the format:

```
<client-ip> - - [<timestamp>] "<METHOD> <path> HTTP/<version>" <status> <size>
```

Write /app/report.json as a single JSON object with exactly these three keys:

1. `total_requests` — an integer, the total number of log lines (requests) in
   the file.
2. `unique_ips` — an integer, the count of distinct client IP addresses that
   appear in the file.
3. `top_path` — a string, the request path (e.g. `/index.html`) that appears
   most often across all requests. If there is a tie, use the path that
   reaches the highest count first when scanning the file from top to bottom.

Success criteria:

1. /app/report.json exists and contains valid JSON.
2. The JSON object has the keys `total_requests`, `unique_ips`, and `top_path`
   with no other keys required.
3. `total_requests` equals the number of non-empty lines in /app/access.log.
4. `unique_ips` equals the number of distinct client IP addresses in
   /app/access.log.
5. `top_path` equals the most frequently requested path in /app/access.log.
