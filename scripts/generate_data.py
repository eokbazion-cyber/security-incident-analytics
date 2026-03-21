import random
import csv
from datetime import datetime, timedelta

# Configuration
NUM_RECORDS = 1000
USERS = ["jdoe", "asmith", "mbrown", "tjohnson", "admin", "finance01"]
LOCATIONS = ["US", "UK", "DE", "IN", "CA"]
DEVICES = ["Windows", "MacOS", "Linux", "Mobile"]
EVENT_TYPES = ["success", "failure"]
SEVERITY_MAP = {
    "success": "low",
    "failure": random.choice(["medium", "high"])
}

# Generate random IP
def generate_ip():
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

# Generate timestamps within last 7 days
def generate_timestamp():
    now = datetime.now()
    delta = timedelta(days=random.randint(0, 7), hours=random.randint(0, 23))
    return (now - delta).strftime("%Y-%m-%d %H:%M:%S")

# Write CSV
with open("../data/security_logs.csv", mode="w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["timestamp", "username", "source_ip", "event_type", "severity", "location", "device"])

    for _ in range(NUM_RECORDS):
        event = random.choice(EVENT_TYPES)
        severity = "low" if event == "success" else random.choice(["medium", "high"])

        writer.writerow([
            generate_timestamp(),
            random.choice(USERS),
            generate_ip(),
            event,
            severity,
            random.choice(LOCATIONS),
            random.choice(DEVICES)
        ])

print("Security log data generated successfully.")