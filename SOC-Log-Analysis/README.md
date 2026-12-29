# SOC Log Analysis and Suspicious Login Detection

## Project Overview
A Python-based security log analysis project that identifies
suspicious login activities from CSV login records.

## Technologies Used
- Python
- CSV
- Collections (Counter)

## Features
- Detects repeated failed login attempts from an IP address.
- Detects repeated failed login attempts for a username.
- Detects successful logins after repeated failures.
- Assigns practice severity levels to alerts.
- Generates a suspicious_report.csv file.

## Project Structure
- main.py - Reads and displays login records.
- detector.py - Analyzes logs and detects suspicious activity.
- login_logs.csv - Sample login records.
- suspicious_report.csv - Generated security alert report.

## How to Run
1. Open the project folder in VS Code.
2. Open the terminal.
3. Run:

   python main.py

4. Run:

   python detector.py

5. Check suspicious_report.csv for the detected alerts.

## Note
This is a learning project using sample login data.
Detection thresholds and severity levels are configured
for demonstration and are not production security rules.

## Limitations
- Uses sample login data rather than live system logs.
- Detection thresholds are fixed for demonstration.
- Failed login attempts are counted across the entire dataset.
- Does not currently use time-based detection windows.
- Alerts require manual investigation before treating activity as malicious.