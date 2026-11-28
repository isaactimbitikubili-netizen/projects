# WISP — Node 1 evidence pack

Working copy of the Xen-Fi / Maurice analysis, copied into the workspace on
2026-11-28. The vault holds the decisions and distilled facts; this folder holds
the raw evidence, the scripts, and the reports that support them.

## Layout

| Path | Contents | Git |
|---|---|---|
| `raw/` | Xen-Fi sales, float and disbursement exports | ignored (customer PII) |
| `media/` | Dashboard screenshots, MTN plan screenshots, site photos | ignored (personal) |
| `analysis/` | Scripts, CSV outputs, charts, reports | scripts/reports tracked; row-level CSVs ignored |
| `concept/` | Hotspot login mock, WISP financial calculator | tracked |
| `routeros/` | `routeros_health.rsc` — read-only SNMP + daily health export | tracked |

The unredacted originals remain at `~/Desktop/WISP/`. Credentials in
`scorecard.csv`, `asset_register.csv` and `TRACKING_MECH.md` were redacted in this
copy; do not copy them back.

## Refresh

```bash
cd ~/workspace/projects/wisp
./refresh.sh
```

Needs Python 3. `matplotlib` is only needed for the two charts; the script skips
them if it is absent.

The scripts read `raw/` and write `analysis/`, so they run from anywhere. The
reports (`REPORT.md`, `TRACKING_MECH.md`, `REFERENCE_STACK.md`) are hand-written
narratives around those tables; regenerate the tables, then update the prose by
hand where a number changed.

New Xen-Fi export: overwrite the page files in `raw/` (keep the names), run
`./refresh.sh`, then update the vault only in Green.

## What is where

- `analysis/REPORT.md` — sales, unit economics, outage, governance, recommendations (v3, 28 Nov 2026).
- `analysis/TRACKING_MECH.md` — what is physically there, the 0–3 capability score, daily/weekly cadence.
- `analysis/REFERENCE_STACK.md` — generic UG microWISP hardware/software/regulatory frame.
- `analysis/scorecard.csv` — 25/100 capability, 32/100 operational health; target 80.
- `analysis/daily_tracking.csv` — one-row-per-day sheet; replace the example row with real data.
- `analysis/metrics_dictionary.csv` — definition, target, cadence and owner for every metric.
- `analysis/reference_bom.csv` — tiered hardware BOM with indicative UGX prices.

## Vault links

- `vault/References/node1-register.md` — facts, ladder, cash, regulatory status.
- `vault/Logs/wifi-field-log.md` — append-only evidence rows.
- `vault/Instruments/node1-step.md` — the weekly Numbers / People / Blocked instrument.
- `consulting/pipeline.md` — the Maurice / Node 1 lead and its dated next action.

## Caveats

- The sales export has no price column; revenue is reconstructed from the live
  catalogue and the float ledger. Prices changed historically (Weekly 6,009,
  Monthly 25,000), so do not overwrite the old rows with current prices.
- `build_ops.py` hard-codes the top-10 usage figures and the closing balance from
  the 28 Nov dashboard screenshots; they are not in the CSV exports. Update them
  when a new usage export lands.
- 70% of sales are anonymous paper vouchers, so churn and ARPU are only
  measurable for the mobile-money subset.
- The 37-day October gap was a regulatory takedown, not a hardware or cap
  failure. Treat the 2026-12-12 UCC deadline as the top risk.
