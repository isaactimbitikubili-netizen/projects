# Maurice Network — Tracking Mechanism

**Purpose:** a repeatable way to baseline, track, compare and improve Maurice's actual network
against the reference stack. It is built around what is physically there, not an idealised
design.

**Verified inventory (Nov 2026):** 1× MikroTik RB951Ui-2HnD, 11× Mercury MW325R, at least
1× TP-Link TL-WR840N, 1× Nokia WiFi Beacon 1.1 (not functional), MTN WakaNet Fibre
100 Mbps / 1.5 TB FUP, Xen-Fi cloud billing. All radios are 2.4 GHz, 10/100, unmanaged.
The October photo is the network **taken down**; it went back up in early November.

**Current score: 25/100 capability, 32/100 operational health. Target: 80/100.**

---

## 1. What is actually there

### 1.1 Asset inventory

```
MTN ONT ──► RB951Ui-2HnD ──► [switch?] ──► 11× Mercury MW325R
  100/1.5TB        │                       └─ 1× TP-Link TL-WR840N
                   └─ 2.4 GHz hotspot        (wired or repeating — confirm)
```

Full register: `asset_register.csv`. Summary:

| Asset | Model | Role | Key fact |
|---|---|---|---|
| CORE-01 | MikroTik RB951Ui-2HnD | Core router / NAT / hotspot | 2012-era, 2.4 GHz, 5×10/100, default creds on label |
| AP-01…AP-11 | Mercury MW325R | AP / repeater | 300 Mbps 2.4 GHz, 5 V 0.6 A, plastic box |
| AP-12 | TP-Link TL-WR840N v6.20 | AP / router | 300 Mbps 2.4 GHz, 5 V 0.6 A, plastic box |
| AP-13 | Nokia WiFi Beacon 1.1 | Mesh AP (spare) | AC1200 dual-band, **not functional** |
| WAN-01 | MTN WakaNet Fibre | Upstream | 100 Mbps / **1.5 TB FUP** / 2 Mbps after cap / 110k/month |
| SVC-01 | Xen-Fi | Billing / hotspot | Works for sales; **no backend package enforcement** |

Three things follow immediately:

1. **13 radios, all 2.4 GHz.** Only three non-overlapping channels (1/6/11). In a dense site,
   co-channel interference — not the 100 Mbps WAN — is the capacity ceiling.
2. **The RB951 has only 4 LAN ports.** Eleven APs cannot be wired directly to it. There must
   be a switch (not visible in the photos) or the APs are daisy-chained/repeating wirelessly.
   If they repeat, every hop halves throughput and adds latency. **Confirm the topology before
   buying anything.**
3. **No AP is managed.** Mercury and TL-WR840N have no SNMP, no controller, no per-client
   telemetry. The only device you can truly monitor is the RB951.

### 1.2 The pipe

The MTN screenshot confirms the plan:

| Plan | Price | FUP | Behaviour at FUP |
|---|---:|---:|---|
| 40 Mbps | 70,000 | 750 GB | throttle to 2 Mbps |
| **100 Mbps** | **110,000** | **1.5 TB** | **throttle to 2 Mbps** |
| 200 Mbps | 150,000 | 2 TB | throttle to 2 Mbps |
| 500 Mbps | 300,000 | 2.5 TB | throttle to 2 Mbps |

- 3-month and 6-month discounts exist (100 Mbps: 300k/3 months, 550k/6 months).
- The FUP is per 30-day cycle, not calendar month.
- **At the current post-restart run-rate (41.3 GB/day), a 30-day cycle projects to 1.24 TB —
  83% of the 1.5 TB cap.** The current cycle (from early Nov) projects lower (~950 GB, 63%)
  because the first week was near zero. The risk is the next cycle, not this one.
- **At 100%, speed drops to 2 Mbps shared across all users.** Fourteen users would get
  ~143 kbps each. That is a business-ending event, not a slowdown.
- The **200 Mbps / 2 TB plan is the best FUP upgrade**: +40k/month for +500 GB and double the
  speed. The 500 Mbps / 2.5 TB plan is +190k for +1 TB — worse value for this use case.

### 1.3 The October takedown — corrected outage

The 37-day gap (30 Sep → 5 Nov) was **not** a hardware failure or a cap suspension. Maurice
took the network down in October because of UCC enforcement fear, then reinstalled it in early
November when no enforcers came to the area.

- Cost at the August net run-rate: **~UGX 1.34M of net revenue foregone**.
- The same gear went back up, unchanged — including the default credentials and the plastic
  boxes.
- This is the strongest evidence that **regulatory risk is the #1 risk**, ahead of hardware,
  backhaul and competition. The 12 Dec 2026 deadline is 14 days away; another takedown would
  cost another ~1.3M.

**Tracking implication:** regulatory status is not a compliance footnote; it is the first
metric on the daily sheet and the first item on the scorecard.

### 1.4 What the photos show

These are physical findings, not opinions:

- **RB951 label:** `admin` / `<redacted>` and WiFi key `<redacted>` printed on the case. If the
  device is reachable, anyone with physical access can log in. **P0.**
- **Mercury MW325R label:** SSID `MERCURY_3EBC`, default admin page `mefogin.cn`, 5 V 0.6 A.
- **TP-Link TL-WR840N label:** SSID `TP-Link_6BFC`, wireless password `<redacted>`, default
  access `tplinkwifi.net`, 5 V 0.6 A.
- **Enclosures:** standard PVC junction boxes. Indoor routers and their 5 V adapters sit
  inside; antennas pass through drilled holes; no ventilation, no heat sink, no cable glands,
  no drip loop, no surge arrestor.
- **Power:** the mains cable is heated/stripped and its conductors are twisted onto the adapter
  prongs, then taped. No plug, no strain relief, no enclosure. **Shock/fire risk.**
- **Cabling:** the TP-Link photo shows Ethernet pairs stripped and twisted directly into the
  router — no RJ45 crimp, no strain relief, no surge protection.
- **Nokia Beacon:** not functional, so the only 5 GHz asset is out of service.

An indoor router in a sealed box in direct sun can exceed 60 °C; the hardware is rated to
~40 °C. Heat and water ingress are plausible contributors to the 87% "Lost" sessions —
alongside 2.4 GHz interference. The taped mains connection is a separate safety risk, not a
performance one.

---

## 2. The tracking model

Seven layers, from static to dynamic:

| Layer | Question | Examples |
|---|---|---|
| **L0 Asset** | What do we have, where, and how is it connected? | register, topology, firmware, credentials |
| **L1 Availability** | Is it up? | WAN, core uptime, AP reachability, reboots |
| **L2 Capacity** | How much can it carry? | FUP, active users, clients/AP, peak throughput |
| **L3 Quality** | Is it good? | latency, loss, jitter, session loss, complaints |
| **L4 Commercial** | Is it making money? | sales/day, ARPU, voucher stock, float |
| **L5 Physical** | Is it safe? | enclosure temp, PSU, cable, mains/battery |
| **L6 Security/Compliance** | Is it legal and secure? | default creds, WPS, type approval, agency |
| **L7 Governance** | Is it controlled? | change log, approvals, related-party disclosure |

The layers are deliberately ordered: a network can be "up" (L1) and still be unusable (L3),
unprofitable (L4), unsafe (L5), illegal (L6) or uncontrolled (L7).

---

## 3. Metrics and thresholds

Full definitions in `metrics_dictionary.csv`. The operational core:

| ID | Metric | Green | Amber | Red | Source |
|---|---|---|---|---|---|
| L1-1 | WAN up | >99.5% | 98–99.5% | <98% | RB951 / MTN |
| L1-2 | Core uptime | >30 d | 7–30 d | <7 d | RB951 |
| L1-3 | APs reachable | 100% | 90–99% | <90% | ping |
| L2-2 | FUP used | <70% | 70–90% | >90% | MTN app |
| L2-3 | Days to FUP | >10 | 5–10 | <5 | calculated |
| L2-4 | Active users | >80% baseline | 50–80% | <50% | Xen-Fi |
| L2-5 | Clients/AP | <15 | 15–25 | >25 | DHCP/ARP |
| L3-1 | Latency | <50 ms | 50–100 ms | >100 ms | ping |
| L3-2 | Loss | <1% | 1–3% | >3% | ping |
| L3-4 | Session "Lost" | <10% | 10–30% | >30% | Xen-Fi |
| L3-5 | Auth success | >98% | 95–98% | <95% | Xen-Fi/RADIUS |
| L4-1 | Sales/day | >20 | 15–20 | <15 | Xen-Fi |
| L4-4 | ARPU | >1,000 | 700–1,000 | <700 | Xen-Fi |
| L4-6 | Voucher stock | >21 d | 7–21 d | <7 d | stock |
| L4-7 | Float | >5 d | 2–5 d | <2 d | float |
| L5-2 | Enclosure temp | <40 °C | 40–50 °C | >50 °C | sensor |
| L6-1 | Default creds | 0 | 0 | >0 | audit |
| L6-6 | Agency status | signed | in progress | none | contract |

**Current reds:** L3-4 (87% Lost), L5-2 (unknown/likely high), L6-1 (default creds on every
device), L6-6 (no agency), L4-7 (23k float ≈ 1.5 days), L2-3 (FUP risk next cycle).

---

## 4. How to collect with the current gear

### RB951 — the only real telemetry source

- Enable SNMP read-only (see `routeros_health.rsc`), poll with LibreNMS or Zabbix for uptime,
  CPU, memory, interface counters and the wireless registration table.
- Run the daily export script: identity, resource, routerboard, interfaces, IP/routes,
  wireless registration, hotspot active, DHCP leases, error logs.
- Key screens: `/interface wireless registration-table` (signal, tx/rx rate, uptime per
  client), `/ip hotspot active` (who is online), `/ip dhcp-server lease` (client count),
  `/system resource` (CPU/memory).

### Mercury / TP-Link — the blind spot

No SNMP, no controller, no API. What you can do:

- **ICMP ping** each AP every 5 minutes from a small monitoring box; track loss and latency.
- **DHCP/ARP count** on the RB951 if the APs are in bridge/AP mode; if they are in router mode,
  each has its own NAT and you must log into each one.
- **Wi-Fi scan** from the RB951 or a phone at each site to see co-channel APs and signal.
- **Physical walk-test** weekly: signal at the edges, speed test, channel scan.
- **Complaint log** tagged by AP/site.

This is the argument for replacing them: you cannot optimise airtime you cannot see.

### MTN — FUP

- Check the MTN app/portal daily for GB used and cycle end date.
- Record `fup_gb`, `fup_pct`, `days_to_fup` in `daily_tracking.csv`.
- Alert at 80% and 90%; have a mitigation plan (reduce unlimited packages, add a second WAN,
  or upgrade to 200 Mbps/2 TB).

### Xen-Fi — commercial

- Daily export of sales, gross/net, vouchers, active users, sessions, data usage, package mix.
- Weekly: session termination report ("Lost"), ARPU, top users, voucher stock.
- Reconcile daily with the MoMo float and the physical voucher stock.

### Power/physical — manual

- Thermometer in the enclosure at 14:00 (or a cheap Bluetooth sensor).
- Visual check of PSU, cable, water ingress, antenna connectors.
- Mains log (if no smart plug, note outages in the daily sheet).

### First walk-through — 2 hours

Do this once, with Maurice or the installer, and fill the register:

1. Trace the WAN: ONT → RB951 port → switch (if any) → each AP. Photograph every run.
2. For each AP: is it in **AP/bridge mode** or **router mode**? Router mode means double NAT.
3. Record IP, MAC, serial, firmware, SSID, channel, TX power, and physical location.
4. Confirm whether any AP is a **wireless repeater** (throughput halves per hop).
5. Check the RB951: firmware, CPU/memory, firewall, hotspot profile, DHCP, DNS.
6. Photograph each enclosure, PSU, antenna connector and cable entry.
7. Measure the enclosure temperature at 14:00.
8. Speed-test at each AP (peak and off-peak); note signal at the edge.
9. Check the MTN app: cycle start, GB used, FUP %.
10. List every default credential and change it the same day.

---

## 5. Cadence

### Daily — 5 minutes

Fill `daily_tracking.csv`:

1. WAN up? latency? loss?
2. FUP GB, %, days to FUP.
3. Sales, gross, net, vouchers sold, voucher stock.
4. Float balance.
5. APs offline, complaints.
6. Any change made (package, price, firmware, cabling).

### Weekly — 30 minutes

- Clients per AP, channel scan, signal walk-test.
- Session "Lost" %, auth success, average session.
- ARPU, top 10 users, voucher vs MM mix.
- Stock days, float days.
- Security spot check: new devices, default SSIDs, WPS.

### Monthly — 2 hours

- P&L: net revenue, owner draw, costs, surplus.
- FUP forecast for the next cycle.
- Firmware/credential audit; type-approval certificates.
- Physical inspection: enclosures, PSUs, cables, surge.
- Update `scorecard.csv`; re-score 0–3.
- Compliance: agency contract, KYC, data protection, UCC status.

### Per change

- Log every package/price/firmware/cabling change with who, what, when, why.
- Package changes require a second approval (this is the Night Owl lesson).

---

## 6. Baseline scorecard — 25/100

`scorecard.csv` weights 12 areas. The current position:

| Area | Weight | Score | Weighted | Why |
|---|---:|---:|---:|---|
| Licensing | 15 | 0 | 0 | Grey reseller; October takedown; no agency |
| Backhaul | 15 | 2 | 10 | 100 Mbps is decent; 1.5 TB FUP is a cliff; resale prohibited |
| Edge | 10 | 1 | 3.3 | RB951: 2.4 GHz, 10/100, 2012-era |
| Access | 10 | 1 | 3.3 | 11× 2.4 GHz consumer routers, unmanaged |
| Billing | 10 | 1 | 3.3 | Xen-Fi frontend; Night Owl not enforced |
| Vouchers | 5 | 1 | 1.7 | Daily Normal only; 500 tier MM-only |
| Payments | 5 | 2 | 3.3 | MoMo + vouchers; no batch/agent float |
| Monitoring | 10 | 0 | 0 | No SNMP/alerting; 87% Lost invisible |
| Power | 5 | 0 | 0 | No visibility; plastic boxes in sun |
| Physical | 5 | 0 | 0 | Sealed boxes, taped prong connection, exposed pairs |
| Security | 5 | 0 | 0 | Default creds printed on labels |
| Governance | 5 | 0 | 0 | Admin set Night Owl for own benefit |
| **Total** | **100** | | **25.0** | **Target 80** |

The score is deliberately harsh: a 2 means "defined and documented", not "working". Most areas
are 0–1 because there is no evidence, not because nothing works.

---

## 7. One-number health index

For a weekly management number, use the six operational components:

| Component | Weight | Baseline | Why |
|---|---:|---:|---|
| Availability | 20% | 50 | 37-day takedown; otherwise up |
| Quality | 25% | 20 | 87% Lost, 2.4 GHz congestion |
| Capacity | 15% | 40 | 100 Mbps but FUP cliff; 13× 2.4 GHz |
| Commercial | 20% | 40 | 18.9 sales/day, below break-even |
| Physical/Power | 10% | 20 | Plastic boxes, taped power connection, no surge |
| Security/Compliance | 10% | 5 | Default creds, no agency |

**Weighted health = 32/100.** Target 80 by Q2 2027.

This is the number to put on one line at the top of the weekly review. It moves when the
network gets safer, faster, more reliable or more profitable — not when a single metric looks
good.

---

## 8. Surpass plan

### 0–14 days — stop the bleeding

- Start the agency application/registration with UCC/KACITA and one licensed ISP. The network
  was already down 37 days for fear of enforcement; another takedown is the biggest risk.
- Stop selling Night Owl until the backend profile exists.
- Change every default credential: RB951 admin and WiFi, Mercury/TP-Link admin and WiFi.
  Cover the labels; disable WPS and WAN admin.
- Replace the taped prong connection with a proper plug/PSU; fix the exposed Ethernet pairs; add a drip loop and a
  surge arrestor.
- Start `daily_tracking.csv` today.

### 30 days — see the network

- Deploy a small monitoring box (Raspberry Pi/old PC) with LibreNMS/Zabbix: SNMP to the
  RB951, ICMP to every AP, MTN latency/loss.
- Move to the 200 Mbps / 2 TB FUP plan (+40k/month) or an agency/wholesale line; keep a
  second WAN (LTE/5G) for failover.
- Pilot 2× 5 GHz APs in Block B (EAP225) at the busiest site; compare session loss, latency
  and complaints before/after.
- Put a thermometer in one enclosure; record the afternoon temperature.

### 60 days — replace the ceiling

- Replace the RB951 with an L009 or RB5009 core; put the APs behind a PoE switch.
- Add 4–6× 5 GHz APs; retire the weakest Mercury units; use the Nokia Beacon only if it can
  be made functional as a 5 GHz AP.
- Migrate billing to Tamu/NetOS with RADIUS; enforce every package in the backend.
- Re-score: target 50/100.

### 90 days — manage it

- Full 5 GHz Block B plan; per-AP client/airtime reporting; channel plan; capacity review.
- Solar/UPS on the core and the busiest APs; monitor battery/mains.
- Agency contract signed; type approvals on file; KYC/data-protection pack.
- Weekly review using the health index; monthly scorecard.
- Target 70/100; 80 by Q2 2027.

---

## 9. Physical and security remediation

### Enclosures

- Replace PVC junction boxes with **IP65 enclosures** with a heat sink/vent, cable glands and
  a DIN rail; or move the routers indoors and run **PoE Ethernet** to outdoor APs.
- Add a **drip loop** on every cable; use UV-rated Cat6; seal unused holes.
- Use **bulkhead connectors/pigtails** for antennas; do not pass antennas through drilled
  holes without strain relief.
- Ground the enclosure/mast; add **surge arrestors** on Ethernet and power.
- Put a **temperature sensor** inside; alert above 50 °C.

### Power

- Replace 5 V consumer adapters with a **DIN-rail 5 V/12 V PSU** or PoE injectors.
- The taped prong connection is a shock/fire risk; replace it with a proper plug or DIN-rail PSU now.
- Add a **UPS or 100 W solar + 50 Ah LiFePO4** kit for the core; 8–12 h runtime.
- Label every cable and PSU; keep a spare.

### Security

- Unique admin password per device; store in a password manager.
- WPA2-AES (not WEP/TKIP); disable WPS, UPnP and WAN admin.
- Put management on a separate VLAN/SSID; never expose the admin UI to the hotspot.
- Update firmware; the RB951 is likely EOL — plan replacement.
- Remove or cover the credential labels; a public box should not advertise its password.
- Quarterly audit: default creds, WPS, firmware, open ports, rogue APs.

---

## 10. What to buy/change first

| Priority | Item | Indicative cost | Why |
|---|---|---:|---|
| 1 | Agency/legal + type approvals | contract + USD 20–100/model | The October takedown cost 1.34M; compliance is cheaper |
| 2 | 200 Mbps / 2 TB FUP or agency wholesale | +40k/month or contract | Doubles headroom; avoids the 2 Mbps cliff |
| 3 | Monitoring box + SNMP/ping | 200–300k | You cannot manage what you cannot see |
| 4 | L009/RB5009 core | 650–950k | Removes the 2.4 GHz/10/100 core bottleneck |
| 5 | 4× 5 GHz EAP225 + PoE switch | ~1.9m | Replaces the 2.4 GHz ceiling |
| 6 | IP65 enclosures + surge + PSUs | ~600k | Fixes heat, water, electrical risk |
| 7 | 100 W solar/UPS | ~600k | Keeps the core up |

A phased budget of **~3.5–4.5M UGX** covers items 3–7 at the main site; the backhaul and
compliance are monthly/contractual.

---

## 11. Files

| File | Use |
|---|---|
| `asset_register.csv` | 16 known assets; fill in locations, IPs, modes, MACs |
| `metrics_dictionary.csv` | 38 metrics with definitions, sources, thresholds |
| `scorecard.csv` | 12-area baseline (25/100) and 90-day target |
| `daily_tracking.csv` | Daily log template (one example row) |
| `routeros_health.rsc` | SNMP + daily health export for the RB951 |
| `REFERENCE_STACK.md` | Generic UG microWISP stack and gap analysis |
| `reference_bom.csv` | Tiered hardware BOM |
| `REPORT.md` | Sales/operations review |

---

## 12. Caveats

- The asset register uses the confirmed models but leaves locations/IPs/modes as TBD; fill
  them during the first walk-through. The Mercury count is 11 per your confirmation; the
  TP-Link count is at least 1.
- The FUP figures are from the MTN WakaNet terms screenshot; confirm the cycle start date and
  current GB in the MTN app.
- The 25/100 and 32/100 scores are a structured judgement, not an audit; re-score monthly
  with evidence.
- Prices are indicative Kampala retail, Nov 2026.
- This is not legal advice; confirm the agency/type-approval route with UCC and the ISP.
