Analyze `/app/access.log` and save a JSON report at `/app/report.json`.

The report must be valid JSON and include:

- `total_requests`: total number of log entries; for the supplied log, this is `6`.
- `unique_ips`: number of distinct client IP addresses; for the supplied log, this is `3`.
- `top_path`: most-requested request path; for the supplied log, this is `"/index.html"`.
