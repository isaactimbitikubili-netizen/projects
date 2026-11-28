import csv, collections, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(BASE, "raw")
OUT = os.path.join(BASE, "analysis")

sales = list(csv.DictReader(open(os.path.join(OUT, 'xenfi_sales_master.csv'))))
top = [('+256762402436', 70.5, 145), ('+256708001793', 33.67, 89),
       ('+256773882453', 26.79, 81), ('+256795515397', 25.46, 30),
       ('+256762343570', 19.51, 35), ('+256783532085', 18.1, 73),
       ('+256705921347', 13.53, 14), ('+256748851094', 13.42, 26),
       ('+256742452235', 13.33, 7), ('+256743868177', 13.08, 18)]
total = 867.96

with open(os.path.join(OUT, 'usage_top_customers.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['rank', 'phone', 'name', 'data_gb', 'sessions',
                'pct_of_network_data', 'purchases', 'gross_ugx', 'packages'])
    for i, (ph, gb, se) in enumerate(top, 1):
        rs = [r for r in sales if r['payer_phone'] == ph]
        name = rs[0]['payer_canonical'] if rs else '(no matching sale)'
        pk = ' | '.join(sorted({r['package_label'] for r in rs})) or '(none)'
        w.writerow([i, ph, name, gb, se, round(100 * gb / total, 2),
                    len(rs), sum(int(r['gross_ugx']) for r in rs), pk])
print(open(os.path.join(OUT, 'usage_top_customers.csv')).read())

# ---- disbursements split: owner (Maurice) vs other payees
disb_rows = list(csv.DictReader(open(os.path.join(RAW, 'disbursements.csv'))))
maurice = collections.defaultdict(int)
other = collections.defaultdict(int)
for r in disb_rows:
    import re, datetime
    m = re.match(r'^\w{3} (\w{3}) (\d{2}) (\d{4})', r['createdAt'])
    mon, d, y = m.groups()
    month = datetime.datetime(int(y), datetime.datetime.strptime(mon, '%b').month, 1).strftime('%Y-%m')
    amt = int(r['amount'])
    if 'MAURICE' in r['payeeName'].upper():
        maurice[month] += amt
    else:
        other[month] += amt

# ---- implied monthly cost base: revenue - owner draws - other payouts - closing balance
months = {}
for r in csv.DictReader(open(os.path.join(OUT, 'monthly_summary.csv'))):
    months[r['month']] = r
net_total = sum(int(r['net_ugx']) for r in months.values())
draw_total = sum(maurice.values())
other_total = sum(other.values())
closing = 23246
implied = (net_total - draw_total - other_total - closing) / (185 / 30.44)

fixed_days = {'2026-05': 4, '2026-06': 30, '2026-07': 31, '2026-08': 31,
              '2026-09': 30, '2026-10': 31, '2026-11': 28}
with open(os.path.join(OUT, 'monthly_pnl.csv'), 'w', newline='') as fh:
    w = csv.writer(fh)
    w.writerow(['month', 'sales', 'gross_ugx', 'net_ugx', 'owner_draw_ugx',
                'owner_draw_pct', 'other_payouts_ugx', 'implied_cost_503k',
                'residual_implied', 'fixed_cost_750k', 'residual_750k'])
    for m in sorted(months):
        net = int(months[m]['net_ugx'])
        d = maurice.get(m, 0)
        o = other.get(m, 0)
        ic = round(implied * fixed_days.get(m, 30) / 30)
        f7 = round(750000 * fixed_days.get(m, 30) / 30)
        w.writerow([m, months[m]['sales'], months[m]['gross_ugx'], net, d,
                    round(100 * d / net, 1) if net else 0, o, ic,
                    net - d - o - ic, f7, net - d - o - f7])
print(open(os.path.join(OUT, 'monthly_pnl.csv')).read())
print(f'net lifetime      {net_total:,}')
print(f'owner drawings    {draw_total:,}')
print(f'other payouts     {other_total:,}')
print(f'closing balance   {closing:,}')
print(f'implied cost base {implied:,.0f}/month')
