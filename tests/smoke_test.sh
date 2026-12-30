#!/bin/bash

set -euo pipefail

URL="${1:-http://localhost:8080}"
PAGE=$(mktemp)

trap 'rm -f "$PAGE"' EXIT

echo "Test du tableau de bord : $URL"

for tentative in $(seq 1 15); do

    if curl -fsS --max-time 3 "$URL" \
        -o "$PAGE" && grep -qi '<html' "$PAGE"; then

        echo "SUCCES : tableau de bord accessible"
        exit 0

    fi

    echo "Tentative $tentative : en attente..."
    sleep 2

done

echo "ECHEC : tableau de bord indisponible"
exit 1
