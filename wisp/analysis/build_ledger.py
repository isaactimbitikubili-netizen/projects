#!/usr/bin/env python3
"""
Reconcile the XenFi float ledger (transactionspg1-3.csv) to the sales ledger
and quantify the two-sided mobile-money fee.

The float export is not a sales report: it is the wallet that receives MM
collections, pays the 10% operator fee, pays the UGX 30 voucher commission and
funds disbursements. This script joins it back to sales and writes:
  analysis/float_ledger.csv       one row per float event, sale-matched
  analysis/float_summary.csv      totals by event type
  analysis/mm_fee_impact.csv      customer cost vs operator net by package
"""
import csv
import glob
import os
import re
from collections import Counter, defaultdict
from datetime import datetime

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "raw")
OUT = os.path.join(BASE, "analysis")

DATE_RE = re.compile(r"^\w{3} (\w{3}) (\d{2}) (\d{4}) (\d{2}):(\d{2}):(\d{2})")
MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}


def parse(s):
    m = DATE_RE.match(s.strip())
    mon, d, y, H, M, S = m.groups()
    return datetime(int(y), MONTHS[mon], int(d), int(H), int(M), int(S))


def load_sales():
    rows = []
    for path in sorted(glob.glob(os.path.join(RAW, "alltimesalespg*.csv"))):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            for i, r in enumerate(csv.DictReader(fh), 2):
                r["dt"] = parse(r["soldAt"])
                r["_file"] = os.path.basename(path)
                r["_line"] = i
                rows.append(r)
    return rows


def load_ledger():
    rows = []
    for path in sorted(glob.glob(os.path.join(RAW, "transactionspg*.csv"))):
        with open(path, newline="", encoding="utf-8-sig") as fh:
            for i, r in enumerate(csv.DictReader(fh), 2):
                r["dt"] = parse(r["createdAt"])
                r["amt"] = float(r["amount"])
                r["bal"] = float(r["newBalance"])
                r["_file"] = os.path.basename(path)
                r["_line"] = i
                rows.append(r)
    return rows


def main():
    sales = load_sales()
    led = sorted(load_ledger(), key=lambda r: r["dt"])
    start, end = led[0]["dt"], led[-1]["dt"]

    # ---- match MM by card number
    mm_sale = {r["cardNo"]: r for r in sales if r["agentId"]}

    # ---- match vouchers by nearest timestamp (<=2s skew)
    vouchers = sorted([r for r in sales if not r["agentId"] and start <= r["dt"] <= end],
                      key=lambda r: r["dt"])
    used = set()

    def nearest_voucher(dt):
        best, best_d = None, 3.0
        for v in vouchers:
            if id(v) in used:
                continue
            d = abs((v["dt"] - dt).total_seconds())
            if d < best_d:
                best, best_d = v, d
            elif v["dt"] > dt and d > best_d:
                break
        return best

    rows_out = []
    for r in led:
        memo = r["memo"].strip()
        sale = None
        if memo == "collection":
            sale = mm_sale.get(r["vendorTransactionId"])
        elif memo == "voucher txn charges":
            sale = nearest_voucher(r["dt"])
            if sale:
                used.add(id(sale))

        signed = r["amt"] if r["operation"] == "TOPUP" else -r["amt"]
        rows_out.append({
            "created_at": r["dt"].strftime("%Y-%m-%d %H:%M:%S"),
            "request_id": r["requestId"],
            "vendor_txn_id": r["vendorTransactionId"],
            "operation": r["operation"],
            "event": memo,
            "amount": round(r["amt"], 2),
            "signed_amount": round(signed, 2),
            "balance_after": round(r["bal"], 2),
            "card_no": sale["cardNo"] if sale else "",
            "package_id": sale["packageId"] if sale else "",
            "payer_phone": sale["payerNo"] if sale else "",
            "payer_name": sale["payerName"] if sale else "",
            "source_file": r["_file"],
            "source_line": r["_line"],
        })

    # ---- running balance (oldest -> newest, TOPUP before DEDUCT in a request)
    order = {"TOPUP": 0, "DEDUCT": 1}
    rows_out.sort(key=lambda r: (r["created_at"], r["request_id"], order[r["operation"]]))
    bal = 0.0  # the ledger's first row leaves a balance of -30, i.e. it opened at 0
    for r in rows_out:
        bal += r["signed_amount"]
        r["running_balance"] = round(bal, 2)

    cols = ["created_at", "request_id", "vendor_txn_id", "operation", "event",
            "amount", "signed_amount", "balance_after", "running_balance",
            "card_no", "package_id", "payer_phone", "payer_name",
            "source_file", "source_line"]
    with open(os.path.join(OUT, "float_ledger.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        w.writerows(rows_out)

    # ---- summary
    agg = defaultdict(lambda: [0, 0.0])
    for r in rows_out:
        agg[r["event"]][0] += 1
        agg[r["event"]][1] += r["amount"]
    with open(os.path.join(OUT, "float_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["event", "rows", "total_ugx", "direction"])
        for k, (n, amt) in sorted(agg.items()):
            direction = "in" if k == "collection" else "out"
            w.writerow([k, n, round(amt, 2), direction])

    # ---- customer-side fee impact (UGX 110-120 per MM transaction)
    packages = [
        ("Quick Pass", 500), ("Night Owl 11pm-6am", 500),
        ("Daily Normal 24hrs", 1000), ("Daily Smart (24hr)", 1500),
        ("Weekly Unlimited", 6009), ("Monthly Unlimited", 25000),
    ]
    with open(os.path.join(OUT, "mm_fee_impact.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["package", "sticker_ugx", "customer_fee_low", "customer_fee_high",
                    "customer_total_low", "customer_total_high", "operator_net_90pct",
                    "operator_share_low_pct", "operator_share_high_pct",
                    "telco_share_low_pct", "telco_share_high_pct"])
        for name, price in packages:
            net = price * 0.90
            lo, hi = price + 110, price + 120
            w.writerow([name, price, 110, 120, lo, hi, round(net),
                        round(100 * net / lo, 1), round(100 * net / hi, 1),
                        round(100 * (lo - net) / lo, 1),
                        round(100 * (hi - net) / hi, 1)])

    # ---- console report
    print(f"ledger rows      : {len(rows_out)}")
    print(f"window           : {start} -> {end}")
    print(f"MM collections   : {agg['collection'][0]}  UGX {agg['collection'][1]:,.2f}")
    print(f"MM fees (10%)    : {agg['txn charges'][0]}  UGX {agg['txn charges'][1]:,.2f}")
    print(f"voucher fees     : {agg['voucher txn charges'][0]}  UGX {agg['voucher txn charges'][1]:,.2f}")
    print(f"disbursements    : {agg['disbursement'][0]}  UGX {agg['disbursement'][1]:,.2f}")
    print(f"disb fees        : {agg['disbursement txn charges'][0]}  UGX {agg['disbursement txn charges'][1]:,.2f}")
    print(f"matched MM sales : {sum(1 for r in rows_out if r['event'] == 'collection' and r['card_no'])}")
    print(f"matched vouchers : {sum(1 for r in rows_out if r['event'] == 'voucher txn charges' and r['card_no'])}")
    print(f"closing float    : UGX {rows_out[-1]['balance_after']:,.2f}")
    print()
    print(open(os.path.join(OUT, "mm_fee_impact.csv")).read())


if __name__ == "__main__":
    main()
