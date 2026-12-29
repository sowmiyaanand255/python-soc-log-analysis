import csv

with open("login_logs.csv", "r") as file:

    logs = csv.DictReader(file)

    for log in logs:
        print(log)