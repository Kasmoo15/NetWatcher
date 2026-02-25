import yaml
from monitor import ping
from report import generate_report, save_report

devices_status = []

with open("devices.yaml") as f:
    devices = yaml.safe_load(f)

for device in devices["devices"]:
    ip = device["ip"]
    name = device["name"]

    if ping(ip):
        status = "UP"
    else:
        status = "DOWN"

    devices_status.append({
        "name": name,
        "ip": ip,
        "status": status
    })

report = generate_report(devices_status)

file_path = save_report(report)

print("Rapport créé ici :", file_path)
print()
print(report)