import csv
from pathlib import Path
from collections import defaultdict

# Définition des chemins
PROJECT_DIR = Path(__file__).resolve().parent.parent
LOG_FILE = PROJECT_DIR / "logs" / "monitoring.csv"

# Initialisation des statistiques
stats = defaultdict(lambda: {"UP": 0, "DOWN": 0})

# Lecture du fichier CSV
with open(LOG_FILE, "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        host = row["host"]
        status = row["status"]

        stats[host][status] += 1

# Calcul et affichage des résultats
print("\n===== NETWORK MONITORING REPORT =====\n")

for host, data in stats.items():

    up = data["UP"]
    down = data["DOWN"]
    total = up + down

    availability = (up / total) * 100

    print(f"Host: {host}")
    print(f"Total checks: {total}")
    print(f"Successful checks: {up}")
    print(f"Failed checks: {down}")
    print(f"Availability: {availability:.2f}%")
    print("-" * 40)
