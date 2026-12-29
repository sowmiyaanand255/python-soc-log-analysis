
import csv
from collections import Counter

failed_ips = Counter()
failed_users = Counter()
failed_attempts = Counter()
alerts = []

# Read login records
with open("login_logs.csv", "r") as file:
    logs = csv.DictReader(file)

    for log in logs:
        username = log["username"].strip()
        ip = log["ip_address"].strip()
        status = log["status"].strip().lower()

        key = (username, ip)

        if status == "failed":
            failed_ips[ip] += 1
            failed_users[username] += 1
            failed_attempts[key] += 1

        elif status == "success":
            if failed_attempts[key] >= 3:
                alerts.append({
                    "type": "Successful Login After Failures",
                    "username": username,
                    "ip": ip,
                    "count": failed_attempts[key],
                    "severity": "High"
                })

# Collect suspicious IP alerts
for ip, count in failed_ips.items():
    if count >= 4:
        alerts.append({
            "type": "Repeated Failed Logins from IP",
            "username": "Multiple/Unknown",
            "ip": ip,
            "count": count,
            "severity": "High"
        })

# Collect suspicious username alerts
for username, count in failed_users.items():
    if count >= 3:
        alerts.append({
            "type": "Repeated Failed Login for User",
            "username": username,
            "ip": "Multiple/Unknown",
            "count": count,
            "severity": "Medium"
        })

# Generate CSV report
with open("suspicious_report.csv", "w", newline="") as file:
    fields = ["type", "username", "ip", "count", "severity"]
    writer = csv.DictWriter(file, fieldnames=fields)

    writer.writeheader()
    writer.writerows(alerts)

# Display results
print("\n===== SOC SECURITY REPORT =====")
print("Total suspicious alerts:", len(alerts))

for alert in alerts:
    print("\nAlert:", alert["type"])
    print("Username:", alert["username"])
    print("IP Address:", alert["ip"])
    print("Failed Attempts:", alert["count"])
    print("Severity:", alert["severity"])

print("\nReport saved: suspicious_report.csv")
