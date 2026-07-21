There is an Apache-style access log at `/app/access.log`.

Parse the log and generate a JSON report at `/app/report.json` containing:
- `total_requests`: the total number of log entries.
- `unique_ips`: the number of unique client IP addresses.
- `top_path`: the request path that appears most frequently.

Write only the JSON report to `/app/report.json`.