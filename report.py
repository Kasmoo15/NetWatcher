from datetime import datetime
from pathlib import Path


def generate_report(devices_status):

    report_lines = []
    report_lines.append("NetWatcher - Rapport réseau")
    report_lines.append(f"Date : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report_lines.append("")
    report_lines.append("Etat des équipements :")
    report_lines.append("")

    up = 0
    down = 0

    for device in devices_status:
        line = f"{device['name']} ({device['ip']}) : {device['status']}"
        report_lines.append(line)

        if device["status"] == "UP":
            up += 1
        else:
            down += 1

    report_lines.append("")
    report_lines.append(f"Résumé : {up} UP / {down} DOWN")

    return "\n".join(report_lines)


def save_report(report_text):

    Path("logs").mkdir(exist_ok=True)

    filename = datetime.now().strftime("netwatch_%Y-%m-%d.txt")
    filepath = Path("logs") / filename

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(report_text)

    return filepath