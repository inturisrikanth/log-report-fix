There is an access log in the working directory.

Analyze the access log and produce a JSON report saved to ⁠ /app/report.json ⁠.

Your report must satisfy all of the following success criteria:

1.⁠ ⁠The file ⁠ /app/report.json ⁠ must be valid JSON and contain exactly these fields:
   - ⁠ total_requests ⁠
   - ⁠ unique_ips ⁠
   - ⁠ top_path ⁠

2.⁠ ⁠The report must contain:
   - ⁠ total_requests ⁠ = ⁠ 6 ⁠
   - ⁠ unique_ips ⁠ = ⁠ 3 ⁠

3.⁠ ⁠The report must contain:
   - ⁠ top_path ⁠ = ⁠ /index.html ⁠
