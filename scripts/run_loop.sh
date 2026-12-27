#!/bin/bash

set -e

while true
do
    echo "Démarrage du cycle de supervision : $(date)"

    bash /app/scripts/run_monitoring.sh

    echo "Prochain cycle dans 300 secondes"

    sleep 300
done
