#!/bin/bash

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

HOSTS_FILE="$PROJECT_DIR/config/hosts.txt"
LOG_FILE="$PROJECT_DIR/logs/monitoring.csv"

if [ ! -f "$LOG_FILE" ]; then
    echo "timestamp,host,status" > "$LOG_FILE"
fi

while IFS= read -r HOST || [ -n "$HOST" ]; do

    [ -z "$HOST" ] && continue

    TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

    if ping -c 2 -W 2 "$HOST" > /dev/null 2>&1; then
        STATUS="UP"
    else
        STATUS="DOWN"
    fi

    echo "$TIMESTAMP,$HOST,$STATUS" >> "$LOG_FILE"

    echo "$HOST : $STATUS"

done < "$HOSTS_FILE"
