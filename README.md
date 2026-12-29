# Python SOC Log Analysis

A beginner-friendly Python-based cybersecurity project that analyses authentication logs and identifies suspicious login activities.

## Project Overview

This project analyses sample login records to identify potentially suspicious authentication patterns.

## Technologies Used

- Python
- CSV
- Collections (Counter)

## Detection Features

- Repeated failed login attempts from an IP address.
- Repeated failed login attempts for a username.
- Successful login after repeated failed attempts.
- Severity labels for generated alerts.
- Automatic CSV security report generation.

## Project Structure

- [SOC-Log-Analysis](./SOC-Log-Analysis/) – Main project folder.
- [Project README](./SOC-Log-Analysis/README.md) – Detailed documentation.
- [Detection Code](./SOC-Log-Analysis/detector.py) – Suspicious login detection logic.
- [Sample Login Data](./SOC-Log-Analysis/login_logs.csv) – Sample authentication records.
- [Generated Security Report](./SOC-Log-Analysis/suspicious_report.csv) – Detection results.

## How to Run

Open the project folder in VS Code and run:

```bash
python main.py
python detector.py
```

## Disclaimer

This is an educational project using synthetic login records. Detection thresholds and severity labels are demonstration settings, not production security rules.
