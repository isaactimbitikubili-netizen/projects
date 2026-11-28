# Xen-Fi — Sales, Operations & Governance Review

**Sources:** `alltimesalespg1–5.csv` (4,311 sales), `transactionspg1–3.csv` (2,094 float
events), `disbursements.csv` (22 payouts), XenFi dashboard / usage / packages / hotspot
screens (28 Nov 2026).
**Period:** 28 May → 28 Nov 2026 (185 days). **Prepared:** 28 Nov 2026.
**Revision:** v3 — live catalogue prices, float-ledger reconciliation, owner drawings,
voucher supply and the two-sided mobile-money fee.

---

## 0. What changed in v3

| Finding | Effect |
|---|---|
| Night Owl is UGX 500, not 2,000 | Lifetime gross falls by UGX 96,000 |
| Historical Weekly = 6,009, Monthly = 25,000 | Gross rises by UGX 35,216 vs v2 |
| Float ledger proves a flat 10% gateway fee | All gateways modelled at 90% keep |
| Maurice is the owner; payouts are drawings | Implied cost base ≈ UGX 503k/month |
| Only Daily Normal has a paper voucher | 500/1,500/6,009/25,000 tiers are MM-only |
| Customer pays UGX 110–120 per MM txn | 500 tier costs the customer 610–620, not 500 |

**Corrected lifetime:** **UGX 4,484,216 gross / 4,248,102 net**, reconciling to the
dashboard-adjusted figure (UGX 4,250,346) within **UGX 2,244 (0.05%)**.

---

## 1. Headline numbers

| Metric | Value |
|---|---:|
| Sales recorded | **4,311** |
| Unique cards | 4,311 (none reused) |
| Gross billed | **UGX 4,484,216** |
| Net received | **UGX 4,248,102** (94.7% blended keep) |
| Dashboard "Net Sales" | UGX 4,341,336 |
| True net after voucher commission | UGX 4,250,346 |
| Closing balance, 28 Nov | **UGX 23,246** |
| Owner drawings, Jun–Oct | **UGX 1,060,000** |
| Other payouts, Nov | UGX 108,000 |
| Implied all-in cost base | **~UGX 503,000/month** |
| November net revenue | UGX 371,128 |
| November data | **867.96 GB** |
| November active users | 436 |
| Sessions ending "Lost" | **87%** |
| Break-even run-rate | **~20–24 sales/day** |
| Current run-rate | 22/day (last 9 days), 18.9/day for November |

**Two reconciliation findings:**

1. The dashboard's "Net Sales" is **not net for vouchers**. It adds voucher *face value*
   (3,033 × 1,000 = UGX 3,033,000) to MM *net* (UGX 1,308,336). At 970 proceeds per voucher,
   true voucher proceeds are UGX 2,942,010 — so the dashboard **overstates net by UGX 90,990**.
2. The balance is **UGX 23,246** — roughly 1.5 days of the implied cost base. Liquidity is
   the immediate constraint.

---

## 2. Unit economics: the real cost base and the cap

The owner drawings let us infer the actual cost base, which is far more useful than the
calculator's UGX 750k guess:

> Net revenue 4,248,102 − owner drawings 1,060,000 − other payouts 108,000
> − closing balance 23,246 = **3,056,856 over 6.08 months = ~UGX 503,000/month**.

That is the all-in cost of backhaul, power and operations, implied by the cash that actually
left the business. It also matches the earlier "cash available after payouts" figure
(~507k/month) almost exactly. **The 750k calculator assumption is roughly 50% too high.**

### What the business must earn

November gives the clean current read: **UGX 371,128 net / 867.96 GB = UGX 427.6 per GB**,
**UGX 851 net per active user**, **~2 GB per user**.

| Scenario | Net needed / month | Data at 428/GB | % of 1.5 TB cap | Sales/day at 853 |
|---|---:|---:|---:|---:|
| Cover implied costs (503k) | 503,000 | 1,176 GB | 78% | 19.7 |
| Cover costs + Nov staff (611k) | 611,000 | 1,429 GB | 95% | 23.9 |
| Cover costs + staff + 212k owner draw | 823,000 | 1,925 GB | **128%** | 32.2 |

Three conclusions:

1. **Break-even is close.** At the inferred cost base the business needs ~20 sales/day; with
   the November staff payouts it needs ~24. The last week (22/day) is already at the edge.
2. **The cap only binds at the draw level.** Break-even fits inside 1.5 TB (78–95%). The
   historical owner draw of ~212k/month does not — it needs ~1.93 TB, 28% above the cap.
3. **The fix is yield, not only volume.** To sustain a 212k draw within 1.5 TB, revenue must
   rise to **~549/GB (+28%)**. Repricing the unlimited tiers is the lever.

This is a much healthier picture than v2's 750k assumption: the business is not structurally
broken, it is **under-recovered after the outage and over-drawing relative to its data cap**.

---

## 3. The outage still dominates the history

![Daily sales volume](chart_daily_sales.png)

- Last sale before the gap: **29 Sep 2026 22:21**
- First sale after: **6 Nov 2026 21:31**
- **37 consecutive days at zero.**
- At the August net run-rate (UGX 36,301/day), that is **~UGX 1.34M of net revenue foregone**.
- Only **29 of 190** known pre-outage customers have re-bought (**15% reactivation**).

**The cause is now known — and it was not technical.** The network was deliberately taken down
in October because of UCC enforcement fear, then reinstalled in early November when no
enforcers came to the area. It was not a hardware failure or a cap suspension. That makes the
37-day gap a **regulatory shutdown**, and it is the strongest evidence that compliance risk is
the #1 risk in this business. The same gear went back up unchanged. The 12 Dec 2026 deadline
is 14 days away; another takedown would cost another ~UGX 1.3M.

---

## 4. Products: Night Owl and the voucher bottleneck

![Net revenue by month](chart_monthly_revenue.png)

### 4.1 Night Owl is the defect

Live catalogue (28 Nov): Quick Pass 500 / 4h / 650MB; **Night Owl 11pm–6am 500 / 7h /
unlimited**; Daily Normal 1,000 / 24h / 6GB; Daily Smart 1,500 / 24h / 8GB; Weekend 2,500 /
48h / 15GB (off); Weekly 6,000 / 7d / unlimited; Monthly 20,000 / 30d / unlimited.

- 64 units sold since 10 Nov; **7 buyers**; **two buyers account for 58 units**.
- **83% of Night Owl purchases happen outside 23:00–06:00** — the window is not enforced at
  purchase, and the backend profile does not exist, so the buyer gets 7 hours of unlimited
  access from the moment of purchase.
- Night Owl is roughly **14% of November data (~122 GB)** but only **UGX 32,000** of revenue
  — about **UGX 262/GB**, versus roughly **UGX 5,900/GB realised** on Daily Normal.
- It is the cheapest entry point to uncapped access (500 up front vs 6,000/25,000) and the
  heaviest users have found it.

**Recommendation:** stop selling Night Owl until the backend profile is built. Then either
(a) enforce 23:00–06:00 and add a 5 GB cap, or (b) relaunch it honestly as an all-day
7-hour unlimited pass priced for its data cost (a 3 GB user costs ~1,284 in forgone yield at
428/GB; 500 is below that).

### 4.2 The voucher bottleneck

**Only Daily Normal has a paper voucher.** All 3,033 vouchers are Daily Normal; every other
package is mobile-money-only.

The operator printed **~1,000 vouchers at the start of November**. By 28 Nov, **236** had sold
(23 selling days, ~10.3/day). That leaves **~764 in stock — about 74 days, or ~10 Feb 2027**,
before a reprint.

This matters because the voucher is the cheaper rail on both sides:

| | Voucher | Mobile money |
|---|---:|---:|
| Customer pays on a 1,000 Daily Normal | **1,000** | 1,110–1,120 |
| Operator receives | **970** | 900 |
| Telco share of customer outlay | 3% | 18.9–19.6% |

On a 500 Quick Pass / Night Owl, the gap is worse: the customer pays **610–620** and the
operator receives **450** — the telco takes **26–27%** of the customer's outlay. A 500 voucher
would cost the customer 500 and return 485 to the operator: **a 7.8% revenue uplift and an
18–19% price cut at the same time**.

Waiting ~74 days to print other denominations is a false economy. The working capital tied up
is the **print cost of ~764 cards**, not their UGX 764,000 face value. Order a mixed batch now
(Daily Normal + Quick Pass + Night Owl + Daily Smart), or set up an agent/float model where
one MM collection buys a batch of 500 passes — one 110–120 fee instead of one per pass.

---

## 5. Network experience: slowness, reach, drop rate

The 28 Nov usage screen:

| Metric | Value |
|---|---:|
| Total data, 1–28 Nov | **867.96 GB** |
| Unique users | 436 |
| Sessions | 2,340 |
| Average session | 1h 29m |
| Termination: **Lost** | **87%** |
| Termination: NAS | 11% |
| Termination: clean session | 5% |

- **87% "Lost" is the drop-rate complaint in one number.** Only 5% of sessions end cleanly.
  Check RADIUS interim accounting, idle timeouts and Wi-Fi roaming before buying more backhaul.
- **Top 10 users = 28.5% of data and 22.1% of sessions** — moderate concentration.
- **Two top-10 users (39 GB, 4.5% of the network) have no matching sale** — comped/staff
  accounts, unlinked vouchers, or unauthorised access. Reconcile.
- **Hardware:** the edge is a MikroTik **RB951Ui-2HnD** — a 2012-era single-band 2.4 GHz
  router with 10/100 ports. At 14 active users it is at 36% CPU / 45% memory; 2.4 GHz is the
  wrong band for a 14-user hotspot and explains "reach" and "slowness" better than backhaul.
- **Backhaul:** peak ~20 Mbps, average ~2.9 Mbps over 28 days. Fourteen users sharing 20 Mbps
  at peak is ~1.4 Mbps each — SD video, marginal HD, and a queueing problem at 19:00–22:59
  when 41% of sales happen.

**Fixes, in order:** 5 GHz APs / mesh for coverage → SQM/QoS on the edge → fix session
accounting → only then upgrade the 20 Mbps link.

---

## 6. The float ledger and the two-sided MM fee

`transactionspg1–3.csv` is **not a sales report**. It is the mobile-money **float wallet**:
collections in, operator fees out, voucher commissions out, disbursements out.

**Window:** 28 May → 28 Jul 2026 (61 days). Note: this is the **first** 60 days of the
sales history, not the last 60 days to 28 Nov. If you expected the recent period, the export
filter is pointing at the old csul gateway.

**It reconciles 1:1 to the sales file** — a strong validation of both:

| Event | Rows | Amount |
|---|---:|---:|
| MM collections (TOPUP) | 488 | UGX 564,072.00 |
| MM fees (10%) | 488 | UGX 56,407.90 |
| Voucher fees (UGX 30 each) | 1,112 | UGX 33,360.00 |
| Disbursements | 3 | UGX 433,000.00 |
| Disbursement fees | 3 | UGX 5,400.00 |
| Closing float | | **UGX 35,904.10** |

- **488 of 488** MM sales matched by `vendorTransactionId = cardNo`.
- **1,112 of 1,112** voucher sales matched by timestamp (10 rows carry a 1-second clock skew).
- Every collection is charged **exactly 10%** (500→50, 1,000→100, 25,000→2,500; the 6,009
  weekly rounds to 600/601).
- Every voucher is charged **exactly UGX 30** (3%).
- The three disbursements match `disbursements.csv` (220k, 150k, 63k) plus UGX 1,800 each.

### The fee is two-sided

The customer pays **UGX 110–120 per MM transaction** on their handset; the operator pays 10%
on the float side. Combined, the telco takes a regressive share of the customer's outlay:

| Package | Sticker | Customer pays | Operator nets | Operator share | Telco share |
|---|---:|---:|---:|---:|---:|
| Quick Pass | 500 | 610–620 | 450 | 72.6–73.8% | **26.2–27.4%** |
| Night Owl | 500 | 610–620 | 450 | 72.6–73.8% | **26.2–27.4%** |
| Daily Normal | 1,000 | 1,110–1,120 | 900 | 80.4–81.1% | 18.9–19.6% |
| Daily Smart | 1,500 | 1,610–1,620 | 1,350 | 83.3–83.9% | 16.1–16.7% |
| Weekly | 6,009 | 6,119–6,129 | 5,408 | 88.2–88.4% | 11.6–11.8% |
| Monthly | 25,000 | 25,110–25,120 | 22,500 | 89.6% | 10.4% |

This is the single best explanation for the channel mix: **70% of sales are vouchers because
the voucher rail avoids both the 10% and the 110–120.** It also means the 500 tier is the
least attractive place to sell: the telco takes over a quarter of what the customer spends.

---

## 7. Cash: owner drawings and the implied cost base

`disbursements.csv`: **22 payments, UGX 1,168,000 principal + UGX 26,100 charges (2.2%)**.

| Payee | Payments | Total | Share | Period |
|---|---:|---:|---:|---|
| **TEBANDEKE MAURICE (owner)** | 14 | **1,060,000** | 90.8% | 27 Jun – 18 Oct |
| AGNES NANZIRI | 5 | 46,000 | 3.9% | 17–28 Nov |
| SHARIFA NANKWANGA | 2 | 31,000 | 2.7% | 23–24 Nov |
| FRED KIGOZI | 1 | 31,000 | 2.7% | 13 Nov |

- Maurice's drawings run at **22.7–32.4% of net revenue** each month, including October
  (UGX 2,000 on UGX 6,790 = 29.5%). That is a **profit-share/draw formula**, not a salary.
- **Maurice took nothing in November**; the UGX 108,000 went to Agnes/Sharifa/Fred. Read
  either as staff/agent costs or as a change in who is being paid — clarify before the next run.
- At the inferred **503k/month** cost base, the business roughly broke even over the period:
  Jun–Sep generated ~715k of surplus; October and November lost ~721k; the net result is the
  **23k balance**. The outage consumed the buffer.
- Maurice is paid through **three different phone numbers** (…1511, …8422, …3196). Consolidate
  to one verified payee.

---

## 8. Governance: admin self-dealing against the owner

Maurice is the owner. Isaac Kubili Timbiti is the admin. That makes the following a
**self-dealing finding against the owner**, not a product-tuning question:

- The admin account **+256762402436** is the **#1 customer** (45 purchases) and **#1 data
  user** (70.5 GB, 145 sessions, 8.1% of all network data, 6.2% of all sessions).
- **42 of the 64 Night Owl units (66%)** and roughly **58% of Night Owl traffic** belong to
  that account.
- **88% of the admin's Night Owl purchases** are outside the advertised 23:00–06:00 window.
- The admin states the package was configured **"to my benefit"** and that Night Owl was never
  backend-configured.
- The direct cash is small (42 × 500 = UGX 21,000). The capacity is not: 70.5 GB at the
  implied 579/GB all-in cost is ~UGX 41,000 of network, and the admin is consuming the
  cheapest uncapped product at the owner's expense.

**The real risk is control:** one person can create a package, price it, buy it, and consume
8% of the network with no second approval and no audit trail. That is the gap to close.

**Remediation, in order:**

1. **Tell Maurice before he finds it in an audit.** You have been candid here; extend that to
   the owner in writing, with the transaction list and your proposed reversal.
2. **Reverse the benefit**: reprice the 42 Night Owl units at the standard rate and either
   repay the capacity cost or convert it to a documented, approved owner draw — approved by
   Maurice, not by you.
3. **Freeze package changes** to dual approval. Log who changed what, when, and why; make the
   log immutable. The package configurator must not be able to purchase on his own account.
4. **Disclose related-party usage** in the monthly reporting pack.
5. **Fix Night Owl** before selling another unit (Section 4.1).

I will not help structure this to look like ordinary customer activity. If the intention is to
keep the benefit, the correct route is an open arrangement approved by Maurice — not a hidden
package configuration.

---

## 9. Data quality

`analysis/quality_flags.csv` carries 19 flags. Material items:

1. **9 same-package repeats within 10 minutes** (UGX 13,500 of second transactions) — probable
   POS retries/double charges; two have the phone number written into the name field.
2. **No price column in the sales export.** The catalogue + float ledger now pin the totals,
   but per-sale revenue is still inferred. Add `price`/`amount`.
3. **70% of sales are anonymous vouchers**, so churn/ARPU cannot be measured for most of the
   base. Capture a phone number on voucher redemption.
4. **Historical prices differ from the live catalogue**: Weekly 6,009 (now 6,000), Monthly
   25,000 (now 20,000). Keep a price-history table or reports will not reconcile.
5. **Dashboard accounting:** voucher face value is added to MM net (overstates net by ~91k).
6. **Two top-10 data users with no sale** (39 GB) — reconcile.
7. **Float ledger window mismatch:** the file covers May–Jul, not the last 60 days. Check the
   export filter.
8. **Maurice on three phone numbers** — consolidate.

---

## 10. Recommendations

The generic hardware/software/regulatory frame behind these recommendations is in
`REFERENCE_STACK.md`. The short version: legalise the resale first, replace the capped
backhaul second, enforce packages in the backend third, refresh hardware fourth.

**This week**

1. **Disclose the Night Owl arrangement to Maurice** and propose the reversal (Section 8).
2. **Stop Night Owl sales** until the 23:00–06:00 profile and a data cap exist.
3. **Treat the UCC deadline as P0** — the network was already down 37 days in October for
   fear of enforcement. Complete the agency/registration before 12 Dec; another takedown costs
   ~1.3M.
4. **Fix the 87% "Lost" sessions** — RADIUS interim accounting / idle timeout / roaming.
5. **Reconcile the 39 GB of no-sale usage.**

**This month**

6. **Order a mixed voucher batch** (Daily Normal + Quick Pass + Night Owl + Daily Smart) rather
   than waiting ~74 days for the current stock to deplete.
7. Move to **5 GHz APs + SQM/QoS**; do not buy more backhaul until the loss rate is fixed.
8. Reprice the unlimited tiers so yield/GB is at least **549** — the level needed to sustain
   the historical draw within 1.5 TB.
9. Build a **13-week cash forecast**; the 23k balance is the binding constraint.

**This quarter**

10. Decide the model: **high-yield capped passes** (Daily Normal/Smart/Quick Pass) or
    **unlimited at a much higher price**. The current mix is uncapped supply at capped-pass
    prices.
11. Set an explicit **owner-draw policy** tied to monthly surplus and cap headroom, so the
    business does not distribute its buffer again.

---

## 11. What I need to finish the model

1. **Actual monthly backhaul + power** — confirm the ~503k inference.
2. **Are the November payouts to Agnes/Sharifa/Fred recurring staff costs** or one-off?
3. **Is the 1.5 TB cap per operator SIM or total upstream?**
4. **Confirm the historical Weekly/Monthly prices** (6,009 / 25,000) and when they changed.

With those I can produce a true monthly P&L, a 13-week cash forecast, and a package-mix
model that shows exactly which combination clears the cost base within the cap.

---

## 12. Files

| File | Contents |
|---|---|
| `analysis/xenfi_sales_master.csv` | Clean ledger, 4,311 rows, chronological, with channel/package/gross/net |
| `analysis/monthly_summary.csv` | Monthly volume, gross, net, run-rate |
| `analysis/monthly_pnl.csv` | Net revenue vs owner drawings vs implied/assumed cost base |
| `analysis/disbursement_summary.csv` | Payouts consolidated by payee phone |
| `analysis/float_ledger.csv` | 2,094 float events, sale-matched, with running balance |
| `analysis/float_summary.csv` | Float totals by event type |
| `analysis/mm_fee_impact.csv` | Customer cost vs operator net by package |
| `analysis/package_summary.csv` | Units, revenue, yield basis by package |
| `analysis/channel_summary.csv` | Voucher vs gateway volume, value, keep rate |
| `analysis/customer_summary.csv` | 204 identified customers, lifetime value, packages |
| `analysis/usage_top_customers.csv` | Top-10 data users joined to sales |
| `analysis/quality_flags.csv` | 19 anomalies with source references |
| `analysis/REPORT.md` | This review |
| `analysis/build_sales.py` | Rebuild the sales ledger and summaries |
| `analysis/build_ops.py` | Rebuild usage/disbursement/P&L tables |
| `analysis/build_ledger.py` | Rebuild the float-ledger reconciliation |
| `analysis/REFERENCE_STACK.md` | Generic UG microWISP hardware/software/regulatory reference + gap matrix |
| `analysis/reference_bom.csv` | Tiered hardware BOM with indicative UGX prices |

Regenerate with:

```bash
python3 analysis/build_sales.py
python3 analysis/build_ops.py
python3 analysis/build_ledger.py
```

---

## 13. Method and caveats

- **Revenue:** catalogue and ledger-confirmed prices × units; net = gross × 90% on gateways,
  97% on vouchers. The 10% and UGX 30 fees are directly evidenced in the float ledger.
- **Reconciliation:** model net UGX 4,248,102 vs dashboard-adjusted UGX 4,250,346 (diff 2,244,
  0.05%). The dashboard's own "Net Sales" (4,341,336) is UGX 90,990 higher because it uses
  voucher face value, not proceeds.
- **Cost base:** the ~503k/month figure is inferred from net revenue less owner drawings, other
  payouts and the closing balance. It is not an accounting statement. Confirm against actual
  backhaul/power invoices before relying on it.
- **Customer-side fee:** modelled at UGX 110–120 per MM transaction, as stated. It is paid by
  the customer, not deducted from operator revenue; the table shows the combined share of the
  customer's outlay.
- **Usage:** November totals and top-10 users are transcribed from the Usage Analytics screen.
  The package split (Daily Normal ~78%, Night Owl ~14%, others ~8%) is read from the bar chart,
  not exported; treat those shares as approximate.
- **Voucher stock:** assumes ~1,000 printed at the start of November and 236 sold by 28 Nov;
  adjust if the print run was different.
- **Timestamps:** EAT (GMT+0300), stored local and ISO-8601.
- **Ethics note:** Section 8 is an assessment of the records, not legal advice. If the ownership
  or payout structure is unclear, involve Maurice and an accountant before any reversal.
