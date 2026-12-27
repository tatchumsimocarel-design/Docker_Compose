#!/bin/bash

set -e

PROJECT_DIR="$(cd "$(dirname "$0")/.." && pwd)"

echo "Starting network monitoring..."

# Collect network data
bash "$PROJECT_DIR/scripts/monitor.sh"

# Analyze data and generate report
python3 "$PROJECT_DIR/scripts/analyze.py" \
> "$PROJECT_DIR/reports/availability_report.txt"

echo "Report generated successfully."
