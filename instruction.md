An Apache-style access log is at `/app/access.log`. Parse it and write a JSON summary
report to the absolute path `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

- `total_requests` (integer): the total number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses, where a line's
  client IP is its first whitespace-separated field.
- `top_path` (string): the requested path that appears most often, taken from the
  request line (e.g. the `/index.html` in `"GET /index.html HTTP/1.1"`). Report it
  exactly as it appears in the log, including the leading slash.

Success criteria:

1. A file exists at `/app/report.json` containing a single JSON object with exactly
   the keys `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of request lines in `/app/access.log`.
3. `unique_ips` equals the count of distinct client IP addresses in the log.
4. `top_path` is the request path that occurs in the most requests.
