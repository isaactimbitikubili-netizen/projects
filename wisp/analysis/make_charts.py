#!/usr/bin/env python3
"""Charts for the Xen-Fi sales review."""
import csv
import os
from datetime import date, datetime, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

OUT = os.path.dirname(os.path.abspath(__file__))
BLUE, GREEN, RED, GREY = "#1f6feb", "#1a7f37", "#cf222e", "#6e7781"

# ---------------------------------------------------------------- daily
days, sales = [], []
with open(os.path.join(OUT, "daily_sales.csv"), newline="") as fh:
    for r in csv.DictReader(fh):
        days.append(datetime.strptime(r["date"], "%Y-%m-%d").date())
        sales.append(int(r["sales"]))

ma = []
for i in range(len(sales)):
    w = sales[max(0, i - 6): i + 1]
    ma.append(sum(w) / len(w))

fig, ax = plt.subplots(figsize=(11, 4.2), dpi=160)
ax.bar(days, sales, color=BLUE, alpha=0.35, width=0.9, label="Sales per day")
ax.plot(days, ma, color=BLUE, lw=2, label="7-day average")

ax.axvspan(date(2026, 9, 30), date(2026, 11, 5), color=RED, alpha=0.10)
ax.annotate("37-day blackout\n30 Sep – 5 Nov",
            xy=(date(2026, 10, 17), 48), ha="center", va="top",
            fontsize=9, color=RED, fontweight="bold")

ax.set_ylim(0, 58)
ax.set_ylabel("Sales / day")
ax.set_title("Xen-Fi daily sales — 28 May to 28 Nov 2026", loc="left",
             fontsize=12, fontweight="bold")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%d %b"))
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.grid(axis="y", color="#d0d7de", lw=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "chart_daily_sales.png"))
plt.close(fig)

# ---------------------------------------------------------------- monthly
months, net, per_day = [], [], []
with open(os.path.join(OUT, "monthly_summary.csv"), newline="") as fh:
    for r in csv.DictReader(fh):
        months.append(datetime.strptime(r["month"], "%Y-%m").date())
        net.append(int(r["net_ugx"]))
        per_day.append(float(r["avg_per_active_day"]))

fig, ax = plt.subplots(figsize=(8, 3.8), dpi=160)
bars = ax.bar(months, net, width=22, color=GREEN, alpha=0.85)
ax.axhline(502_977, color=RED, ls="--", lw=1.4)
ax.text(months[-1] + timedelta(days=13), 517_000, "implied cost base ≈ UGX 503k",
        color=RED, fontsize=8.5, va="bottom", ha="right")
ax.axhline(750_000, color=GREY, ls=":", lw=1.2)
ax.text(months[0] - timedelta(days=10), 762_000, "750k calculator",
        color=GREY, fontsize=8, va="bottom", ha="left")
for b, v in zip(bars, net):
    ax.text(b.get_x() + b.get_width() / 2, v + 18_000, f"{v/1000:.0f}k",
            ha="center", fontsize=8, color="#24292f")
ax.set_ylim(0, 1_250_000)
ax.yaxis.set_major_formatter(mtick.FuncFormatter(lambda x, _: f"{x/1000:.0f}k"))
ax.set_ylabel("Net revenue (UGX)")
ax.set_title("Net revenue by month vs implied cost base", loc="left",
             fontsize=11.5, fontweight="bold")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
ax.grid(axis="y", color="#d0d7de", lw=0.6)
ax.set_axisbelow(True)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "chart_monthly_revenue.png"))
plt.close(fig)
print("charts written")
