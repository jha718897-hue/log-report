Your working directory contains an Apache-style access log at /app/access.log. Parse it and write a JSON summary report to exactly /app/report.json.

The report must be a single JSON object with exactly three keys and no others: "total_requests", "unique_ips", and "top_path".

Success criteria:

1. /app/report.json exists and contains valid JSON whose keys are exactly "total_requests", "unique_ips", and "top_path".
2. "total_requests" is an integer equal to the number of request lines in /app/access.log.
3. "unique_ips" is an integer equal to the number of distinct client IP addresses appearing in the log.
4. "top_path" is a string equal to the single most frequently requested path in the log (for example "/some/path").
