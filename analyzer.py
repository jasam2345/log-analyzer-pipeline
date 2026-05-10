# analyzer.py

info_count = 0
error_count = 0
warning_count = 0

# Read log file
with open("logs.txt", "r") as file:
    logs = file.readlines()

# Count log types
for line in logs:
    if "INFO" in line:
        info_count += 1
    elif "ERROR" in line:
        error_count += 1
    elif "WARNING" in line:
        warning_count += 1

# Generate report
report = f"""Log Summary Report
-------------------
INFO: {info_count}
ERROR: {error_count}
WARNING: {warning_count}
"""

# Write report
with open("report.txt", "w") as file:
    file.write(report)

print("Report Generated Successfully!")