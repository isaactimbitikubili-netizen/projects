#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

python3 analysis/build_sales.py >/dev/null
python3 analysis/build_ops.py >/dev/null
python3 analysis/build_ledger.py >/dev/null

if python3 -c 'import matplotlib' 2>/dev/null; then
    python3 analysis/make_charts.py >/dev/null
else
    echo "matplotlib missing — charts skipped" >&2
fi

echo "--- lifetime ---"
awk -F, 'NR>1 {s+=$2; g+=$7; n+=$8} END {printf "sales %d  gross %d  net %d\n", s, g, n}' analysis/monthly_summary.csv
echo "--- latest month ---"
tail -1 analysis/monthly_summary.csv
echo "--- scorecard ---"
tail -1 analysis/scorecard.csv
echo "--- vault ---"
echo "Update vault/References/node1-register.md, vault/Logs/wifi-field-log.md, and consulting/pipeline.md only in Green."
