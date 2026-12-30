import csv
from pathlib import Path
from collections import defaultdict


PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "monitoring.csv"


def calculate_availability(up, down):
    """Calculer le pourcentage de disponibilité."""

    if up < 0 or down < 0:
        raise ValueError("Check counts cannot be negative")

    total = up + down

    if total == 0:
        return 0.0

    return (up / total) * 100


def read_monitoring_data(log_file):
    """Lire les données de supervision depuis un CSV."""

    stats = defaultdict(lambda: {"UP": 0, "DOWN": 0})

    with open(log_file, "r", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            host = row["host"]
            status = row["status"]

            if status not in ("UP", "DOWN"):
                raise ValueError(f"Invalid status: {status}")

            stats[host][status] += 1

    return dict(stats)


def generate_report(stats):
    """Générer le rapport de supervision."""

    lines = ["", "===== NETWORK MONITORING REPORT =====", ""]

    for host, data in stats.items():

        up = data["UP"]
        down = data["DOWN"]
        total = up + down

        availability = calculate_availability(up, down)

        lines.append(f"Host: {host}")
        lines.append(f"Total checks: {total}")
        lines.append(f"Successful checks: {up}")
        lines.append(f"Failed checks: {down}")
        lines.append(f"Availability: {availability:.2f}%")
        lines.append("-" * 40)

    return "\n".join(lines)


def main():
    stats = read_monitoring_data(LOG_FILE)
    print(generate_report(stats))


if __name__ == "__main__":
    main()
