#!/usr/bin/env python3
"""
Merge, validate, sort and summarise Xen-Fi lifetime sales extracts.

Input : alltimesalespg1..5.csv (exported newest -> oldest, 1,000 rows/page)
Output: analysis/xenfi_sales_master.csv        one clean chronological ledger
        analysis/daily_sales.csv               one row per calendar day
        analysis/monthly_summary.csv
        analysis/package_summary.csv
        analysis/channel_summary.csv
        analysis/customer_summary.csv
        analysis/quality_flags.csv
"""
import csv
import glob
import os
import re
import statistics
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "raw")
OUT = os.path.join(BASE, "analysis")
os.makedirs(OUT, exist_ok=True)

# ----------------------------------------------------------------------------
# Pricing from the live Packages screen (28 Nov 2026):
#   Quick Pass UGX 500 / 4h / 650MB
#   Night Owl 11pm-6am UGX 500 / 7h / unlimited
#   Daily Normal (24hrs) UGX 1,000 / 24h / 6GB
#   Daily Smart (24hr) UGX 1,500 / 24h / 8GB
#   Weekend UGX 2,500 / 48h / 15GB (disabled)
#   Weekly (unlimited) UGX 6,000 / 7d
#   Monthly (unlimited) UGX 20,000 / 30d
# The aggregate reconciles to the 28 Nov dashboard within UGX 40, so these
# are treated as confirmed for the lifetime ledger.
# ----------------------------------------------------------------------------
PRICES = {
    "god_is_able_nets_daily_24hrs": (1000, "confirmed"),
    "god_is_able_nets_daily_max_uno": (1500, "confirmed"),
    "god_is_able_nets_daily_max_duo": (500, "confirmed"),
    "god_is_able_nets__1hrs": (500, "confirmed"),
    # Ledger-confirmed historical prices (May-Jul): weekly 6,009, monthly 25,000.
    "god_is_able_nets_weekly_": (6009, "confirmed"),
    "god_is_able_nets_monthly_": (25000, "confirmed"),
}
LABELS = {
    "god_is_able_nets_daily_24hrs": "Daily Normal 24hrs",
    "god_is_able_nets_daily_max_uno": "Daily Smart (Standard)",
    "god_is_able_nets_daily_max_duo": "Night Owl 11pm-6am",
    "god_is_able_nets__1hrs": "Quick Pass",
    "god_is_able_nets_weekly_": "Weekly Unlimited",
    "god_is_able_nets_monthly_": "Monthly Unlimited",
}
# Net keep rate per channel. The 60-day float ledger shows a flat 10% deducted
# on every mobile-money collection and UGX 30 on every voucher, so both gateway
# and voucher rates are now directly evidenced.
NET_RATE = {"Voucher": 0.9700, "csul_gateway": 0.9000,
            "xenfi_pay_gateway": 0.9000, "iotec_gateway": 0.9000}

MONTHS = {m: i for i, m in enumerate(
    "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
DATE_RE = re.compile(
    r"^\w{3} (\w{3}) (\d{2}) (\d{4}) (\d{2}):(\d{2}):(\d{2}) GMT\+0300")


def parse_sold(s):
    m = DATE_RE.match(s.strip())
    if not m:
        raise ValueError(f"unparseable soldAt: {s!r}")
    mon, d, y, H, M, S = m.groups()
    return datetime(int(y), MONTHS[mon], int(d), int(H), int(M), int(S))


def norm_name(name):
    """Canonical ordering: sort the name tokens so 'A B' == 'B A'."""
    parts = [p for p in re.split(r"\s+", name.strip().upper()) if p]
    return " ".join(sorted(parts))


def read_all():
    rows, seen_files = [], []
    for path in sorted(glob.glob(os.path.join(RAW, "alltimesalespg*.csv"))):
        seen_files.append(os.path.basename(path))
        with open(path, newline="", encoding="utf-8-sig") as fh:
            for line_no, rec in enumerate(csv.DictReader(fh), start=2):
                rec["_file"] = os.path.basename(path)
                rec["_line"] = line_no
                rec["dt"] = parse_sold(rec["soldAt"])
                rows.append(rec)
    return rows, seen_files


def main():
    rows, files = read_all()

    # ---- integrity checks -------------------------------------------------
    card_counts = Counter(r["cardNo"] for r in rows)
    dup_cards = {k: v for k, v in card_counts.items() if v > 1}
    exact = Counter((r["cardNo"], r["packageId"], r["payerNo"], r["soldAt"]) for r in rows)
    dup_rows = sum(v - 1 for v in exact.values() if v > 1)
    bad_fields = [r for r in rows if not r["cardNo"].strip() or not r["packageId"].strip()]

    # page continuity: sorted desc, each page should start older than previous end
    page_bounds = {}
    for r in rows:
        b = page_bounds.setdefault(r["_file"], [r["dt"], r["dt"]])
        b[0] = max(b[0], r["dt"]); b[1] = min(b[1], r["dt"])

    rows.sort(key=lambda r: r["dt"])

    # ---- customer canonicalisation ---------------------------------------
    phone_names = defaultdict(Counter)
    for r in rows:
        if r["payerNo"]:
            phone_names[r["payerNo"]][norm_name(r["payerName"])] += 1
    canonical = {p: c.most_common(1)[0][0] for p, c in phone_names.items()}

    # ---- master ledger ----------------------------------------------------
    master_path = os.path.join(OUT, "xenfi_sales_master.csv")
    with open(master_path, "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow([
            "sale_id", "sold_at_local", "sold_at_iso", "date", "month",
            "hour", "weekday", "channel", "agent_id", "package_id",
            "package_label", "card_no", "payer_phone", "payer_name",
            "payer_canonical", "gross_ugx", "net_ugx", "value_basis",
            "source_file", "source_line",
        ])
        for i, r in enumerate(rows, 1):
            is_voucher = not r["agentId"].strip()
            channel = "Voucher" if is_voucher else r["agentId"]
            price, basis = PRICES[r["packageId"]]
            net_rate = NET_RATE[channel]
            w.writerow([
                i,
                r["dt"].strftime("%Y-%m-%d %H:%M:%S"),
                r["dt"].strftime("%Y-%m-%dT%H:%M:%S+03:00"),
                r["dt"].strftime("%Y-%m-%d"),
                r["dt"].strftime("%Y-%m"),
                r["dt"].hour,
                r["dt"].strftime("%a"),
                channel,
                r["agentId"],
                r["packageId"],
                LABELS[r["packageId"]],
                r["cardNo"],
                r["payerNo"],
                r["payerName"],
                canonical.get(r["payerNo"], "") if r["payerNo"] else "",
                price,
                round(price * net_rate),
                basis,
                r["_file"],
                r["_line"],
            ])

    # ---- helper aggregates ------------------------------------------------
    def value(rs):
        gross = sum(PRICES[r["packageId"]][0] for r in rs)
        net = sum(round(PRICES[r["packageId"]][0] *
                        NET_RATE["Voucher" if not r["agentId"].strip() else r["agentId"]])
                  for r in rs)
        return gross, net

    # daily
    by_day = defaultdict(list)
    for r in rows:
        by_day[r["dt"].date()].append(r)
    start, end = rows[0]["dt"].date(), rows[-1]["dt"].date()
    days = (end - start).days + 1
    with open(os.path.join(OUT, "daily_sales.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["date", "weekday", "sales", "vouchers", "gateway_sales",
                    "gross_ugx", "net_ugx", "active"])
        d = start
        while d <= end:
            rs = by_day.get(d, [])
            g, n = value(rs)
            w.writerow([d, d.strftime("%a"), len(rs),
                        sum(1 for r in rs if not r["agentId"].strip()),
                        sum(1 for r in rs if r["agentId"].strip()),
                        g, n, 1 if rs else 0])
            d += timedelta(days=1)

    # monthly
    by_month = defaultdict(list)
    for r in rows:
        by_month[r["dt"].strftime("%Y-%m")].append(r)
    with open(os.path.join(OUT, "monthly_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["month", "sales", "vouchers", "gateway_sales", "active_days",
                    "avg_per_active_day", "gross_ugx", "net_ugx",
                    "daily_share_pct", "top_package"])
        for m in sorted(by_month):
            rs = by_month[m]
            g, n = value(rs)
            active = len({r["dt"].date() for r in rs})
            top = Counter(LABELS[r["packageId"]] for r in rs).most_common(1)[0][0]
            w.writerow([m, len(rs),
                        sum(1 for r in rs if not r["agentId"].strip()),
                        sum(1 for r in rs if r["agentId"].strip()),
                        active, round(len(rs) / active, 1), g, n,
                        round(100 * sum(1 for r in rs if r["packageId"] ==
                              "god_is_able_nets_daily_24hrs") / len(rs), 1), top])

    # package
    with open(os.path.join(OUT, "package_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["package_id", "package_label", "sales", "share_pct",
                    "gross_ugx", "net_ugx", "unit_price", "price_basis",
                    "first_seen", "last_seen", "vouchers", "gateway_sales"])
        for p in sorted(set(r["packageId"] for r in rows)):
            rs = [r for r in rows if r["packageId"] == p]
            g, n = value(rs)
            w.writerow([p, LABELS[p], len(rs),
                        round(100 * len(rs) / len(rows), 1), g, n,
                        PRICES[p][0], PRICES[p][1],
                        min(r["dt"] for r in rs).date(),
                        max(r["dt"] for r in rs).date(),
                        sum(1 for r in rs if not r["agentId"].strip()),
                        sum(1 for r in rs if r["agentId"].strip())])

    # channel
    with open(os.path.join(OUT, "channel_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["channel", "sales", "share_pct", "gross_ugx", "net_ugx",
                    "net_keep_pct", "first_seen", "last_seen"])
        for ch in sorted(set((r["agentId"] or "Voucher") for r in rows)):
            rs = [r for r in rows if (r["agentId"] or "Voucher") == ch]
            g, n = value(rs)
            rate = round(NET_RATE.get(ch, 0.90) * 100, 2)
            w.writerow([ch, len(rs), round(100 * len(rs) / len(rows), 1),
                        g, n, rate,
                        min(r["dt"] for r in rs).date(),
                        max(r["dt"] for r in rs).date()])

    # customer
    by_phone = defaultdict(list)
    for r in rows:
        if r["payerNo"]:
            by_phone[r["payerNo"]].append(r)
    with open(os.path.join(OUT, "customer_summary.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["payer_phone", "canonical_name", "name_variants", "purchases",
                    "first_purchase", "last_purchase", "days_span", "gross_ugx",
                    "net_ugx", "packages", "channels"])
        out = []
        for phone, rs in by_phone.items():
            g, n = value(rs)
            out.append([phone, canonical[phone],
                        "; ".join(sorted(phone_names[phone])),
                        len(rs),
                        min(r["dt"] for r in rs).strftime("%Y-%m-%d"),
                        max(r["dt"] for r in rs).strftime("%Y-%m-%d"),
                        (max(r["dt"] for r in rs).date() -
                         min(r["dt"] for r in rs).date()).days,
                        g, n,
                        " | ".join(sorted({LABELS[r["packageId"]] for r in rs})),
                        " | ".join(sorted({(r["agentId"] or "Voucher") for r in rs}))])
        for row in sorted(out, key=lambda x: (-x[3], -x[7])):
            w.writerow(row)

    # quality flags
    flags = []
    for k, v in dup_cards.items():
        flags.append(["duplicate_card", k, v, "cardNo appears more than once"])
    for i, r in enumerate(rows):
        pass
    # same payer, two purchases within 60 min
    per_phone = defaultdict(list)
    for r in rows:
        if r["payerNo"]:
            per_phone[r["payerNo"]].append(r)
    for phone, rs in per_phone.items():
        for a, b in zip(rs, rs[1:]):
            gap = (b["dt"] - a["dt"]).total_seconds() / 60
            if gap <= 60:
                flags.append(["rapid_repeat", phone,
                              f"{a['dt']:%Y-%m-%d %H:%M} -> {b['dt']:%Y-%m-%d %H:%M}",
                              f"{gap:.0f} min apart; possible double charge or multi-device"])
    for r in bad_fields:
        flags.append(["missing_key_field", r["_file"], r["_line"], "cardNo/packageId blank"])
    for phone, names in phone_names.items():
        if len(names) > 1:
            flags.append(["name_variant", phone, " | ".join(sorted(names)),
                          "same number, different spelling/order"])
    for r in rows:
        if r["payerNo"] and r["payerName"].strip() == r["payerNo"]:
            flags.append(["phone_in_name_field", r["payerNo"],
                          f"{r['_file']}:{r['_line']} {r['dt']:%Y-%m-%d %H:%M}",
                          "payer name captured as the phone number - POS data-entry glitch"])
    with open(os.path.join(OUT, "quality_flags.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["flag", "key", "detail", "note"])
        w.writerows(flags)

    # ---- console report ---------------------------------------------------
    g, n = value(rows)
    print(f"files merged        : {', '.join(files)}")
    print(f"records             : {len(rows):,}")
    print(f"period              : {start} -> {end}  ({days} days, {days/30.44:.1f} months)")
    print(f"duplicate rows      : {dup_rows}")
    print(f"duplicate cardNos   : {len(dup_cards)}")
    print(f"missing key fields  : {len(bad_fields)}")
    print(f"unique cards        : {len(card_counts):,}")
    print(f"identified customers: {len(by_phone)}")
    print(f"gross (modelled)    : UGX {g:,}")
    print(f"net   (modelled)    : UGX {n:,}")
    print(f"quality flags       : {len(flags)}")
    print()
    print("page continuity (newest -> oldest):")
    for f in files:
        hi, lo = page_bounds[f]
        print(f"  {f}: {hi:%Y-%m-%d %H:%M} -> {lo:%Y-%m-%d %H:%M}")
    print()
    print("sales / 30-day block:")
    for i in range(0, days, 30):
        a = start + timedelta(days=i)
        b = min(start + timedelta(days=i + 29), end)
        rs = [r for r in rows if a <= r["dt"].date() <= b]
        print(f"  {a} .. {b}: {len(rs):5} sales   UGX {value(rs)[0]:>9,} gross")
    print()
    print("busiest days:")
    for d, rs in sorted(by_day.items(), key=lambda x: -len(x[1]))[:5]:
        print(f"  {d} {d.strftime('%a')}: {len(rs)}")
    print()
    print("zero-sale runs > 3 days:")
    run = []
    d = start
    while d <= end:
        if d not in by_day:
            run.append(d)
        else:
            if len(run) > 3:
                print(f"  {run[0]} .. {run[-1]} ({len(run)} days)")
            run = []
        d += timedelta(days=1)
    if len(run) > 3:
        print(f"  {run[0]} .. {run[-1]} ({len(run)} days)")


if __name__ == "__main__":
    main()
