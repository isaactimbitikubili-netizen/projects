# Reference Stack for a Ugandan MicroWISP

**Purpose:** a generic, compliance-aware hardware/software/operating frame for a small
Ugandan WISP, so Maurice's actual setup can be scored against something concrete rather than
against opinion. Prices are indicative Kampala retail, November 2026, and should be re-quoted.

**How to use it:** score each area 0–3 (0 absent, 1 ad hoc, 2 defined, 3 managed), compare
with the reference, then cost the gaps. The gap matrix in Section 8 is the short version.

**What "grey market" means here:** reselling residential/consumer fibre, 5G or SIM data as a
commercial hotspot, usually without a licence and often with hardware that is not type-approved.
It is cheap because the underlying package is subsidised and unmetered; it is now the specific
target of UCC enforcement. The technical stack barely changes when you formalise — the contract
and the compliance obligations do.

**Top five corrections for Maurice's setup**

1. **Legalise the resale** — agency of a licensed ISP before the 12 Dec 2026 deadline. The
   network was already down 37 days in October for fear of enforcement; that shutdown cost
   ~UGX 1.34M.
2. **Replace the capped backhaul** — 100–200 Mbps business fibre/wholesale at 110–295k beats a
   1.5 TB cap at ~550k (assumed).
3. **Enforce packages in the backend** — Night Owl is a frontend promise, not a product.
4. **Refresh the edge/APs** — RB951 (2.4 GHz, 10/100) → L009/RB5009 + 5 GHz Block B APs.
5. **Fix governance** — dual approval, audit log, and disclosure of the admin's related-party
   benefit to the owner.

---

## 1. The regulatory frame — read this first

The grey-market model is changing under your feet. This is the biggest correction to any
"generic WISP" plan.

### 1.1 The deadline

- UCC has given unlicensed Wi-Fi hotspot operators until **12 December 2026** to regularise.
  Enforcement — including removing installations and seizing equipment — begins after that.
- UCC estimates **~4,000 unlicensed hotspot operators**. More than **4,500** have now
  registered interest in licensing or agency, after a deadline extension negotiated through
  Parliament and KACITA.
- UCC's position is blunt: operators buy residential/fibre/5G packages and resell them
  commercially without authorisation. It calls this an economic crime, cites **UGX 148bn/year**
  in lost tax, and says MNOs have lost ~1.5m customers to it.
- **The risk is not theoretical.** Maurice took the network down for **37 days** in October
  because of enforcement fear, then reinstalled it in early November when no enforcers came to
  the area. That shutdown cost ~**UGX 1.34M** of net revenue. The deadline is 14 days away;
  another takedown is the biggest risk in the business.

### 1.2 The two legal routes

| Route | What it means | Cost | Best for |
|---|---|---|---|
| **Agency of a licensed ISP** | You sell on behalf of a licensed ISP/MNO under their licence; no separate telecom licence; revenue-share contract; KYC, data protection, type approval still apply | Contractual share; no licence fee | **Most microWISPs** (UCC estimates >95% of hotspot operators could use this route) |
| **Own licence** | Regional PSP: **USD 12,000/yr** Central, **USD 3,300/yr** other regions; National PSP **USD 20,000/yr**; application **USD 2,500**; annual fee is the higher of the flat figure or **0.89% of audited gross revenue**, plus a **2% levy** | USD 3,300–20,000/yr + 2,500 application | Larger operators with 500+ subscribers and capital |
| **Communal access licence** | For a defined community/group; cheaper than PSP; scope limited to the community | Fee on application — confirm with UCC | Community networks, estates, institutions |

- UCC says complete applications can be licensed in **14 days** (the formal guidance says up
  to 60 days — plan for 60).
- The agency route is explicitly modelled on mobile-money agents: you operate under the
  parent ISP's licence, with UCC guidelines for revenue sharing.
- **The agency route does not remove KYC, data-protection, cybersecurity, consumer-protection
  or equipment-type-approval obligations.** It removes the licence fee, not the compliance.

### 1.3 Equipment type approval

All radio/communications equipment must be **type-approved by UCC before import, sale,
installation or use**. Fees (USD/year):

| Item | Fee |
|---|---:|
| Application processing | 20 |
| Radio equipment <10 W | 100 |
| Radio equipment 11–25 W | 200 |
| Radio equipment 26–50 W | 300 |
| Telecom base station subsystem | 625 |

Buy from an authorised distributor who can produce the type-approval certificate for the
exact model. "Grey imports" that fail type approval are exactly what URA/UCC are targeting at
import. Keep certificates in the site file.

### 1.4 5 GHz spectrum — use Block B, not 5.8 GHz

Uganda's 5 GHz band is ~580 MHz in three blocks:

| Block | Frequency | Licence | Power limit | Use |
|---|---|---|---|---|
| A | 5150–5250 | Exempt | 125 mW (21 dBm) outdoor; 200 mW indoor | Short-range indoor/outdoor |
| A | 5250–5350 | Exempt | 200 mW; TPC + DFS; indoor only for WAS | Indoor |
| **B** | **5470–5725** | **Exempt** | **1 W; DFS + TPC for outdoor** | **Best outdoor PtMP/PtP for a microWISP** |
| C | 5725–5850 | **Licensed** | 4 W outdoor BBFWA | Only with spectrum authorisation |

Most grey-market WISPs default to 5.8 GHz because it is quieter. **That is Block C and needs
a spectrum licence.** The compliant default is **Block B (5470–5725) with DFS/TPC**, or Block A
at low power. This affects both radio choice and configuration.

### 1.5 Fair use is the grey-market trap

MTN's WakaNet/Business Fiber terms are explicit: the unlimited packages are for **personal,
residential and SME use**, not for **redistribution, resale or extension** to other users.
Reselling a residential line is the exact behaviour UCC is enforcing against. The legal
version is an **agency/wholesale contract** with a licensed ISP, or a **dedicated business**
line with resale rights.

---

## 2. Reference architecture

### Tier 0 — single-site starter (50–150 users)

```
Fibre/5G ONT ──► L009 / hAP ac3 (NAT, firewall, hotspot, RADIUS client, queues)
                        │
                   PoE switch
                    ╱        ╲
             EAP225 5GHz   EAP225 5GHz
                        │
                  solar / UPS
```

- **Edge:** MikroTik L009UiGS-2HaxD (gigabit, 2.5G SFP, WiFi 6) or hAP ac3 on a tighter budget.
- **Access:** 2× TP-Link EAP225-Outdoor (AC1200, 5 GHz, PoE) or 2× hAP ac3 as APs.
- **Backhaul:** 100 Mbps business fibre or 5G; LTE failover optional.
- **Software:** Tamu WiFi or NetOS; captive portal; vouchers; MoMo.
- **Power:** 100 W solar + 50 Ah LiFePO4 + controller; 8–12 h runtime.
- **Capex:** ~UGX 3.35m (see `reference_bom.csv`).

### Tier 1 — multi-AP site (150–400 users)

```
Fibre 100–200M + LTE failover ──► RB5009 core
                                      │
                                PoE switch(es)
                             ╱      │      ╲
                          AP1      AP2      AP3 ... 6 APs
```

- **Edge:** MikroTik RB5009UG+S+IN (4-core, 1 GB, 2.5G/10G) — handles PPPoE/hotspot, queues,
  hundreds of users.
- **Access:** 4–6× EAP225-Outdoor; 5 GHz channel plan in Block B; PoE.
- **Backhaul:** 100–200 Mbps business fibre; LTE failover.
- **Software:** Tamu/NetOS with RADIUS; per-user queues; monitoring.
- **Power:** 2× solar kits or one larger; UPS.
- **Capex:** ~UGX 6.65m.

### Tier 2 — multi-site microWISP (400–1,000 users)

```
Fibre 500M ──► RB5009/CCR core ──► PtP LiteBeam ──► remote L009 ──► APs
                                  └► mANTBox PtMP ──► SXTsq CPEs
```

- **Core:** RB5009 or CCR2004; per-site L009 edges.
- **PtMP:** mANTBox 15s sector + SXTsq Lite5 CPEs; PtP LiteBeam 5AC for backbone.
- **Backhaul:** 500 Mbps fibre or wholesale/agency capacity; redundant WAN.
- **Software:** central RADIUS/billing, monitoring (LibreNMS/Zabbix), per-site queues.
- **Power:** solar per site; remote monitoring.
- **Capex:** ~UGX 18.7m.

---

## 3. Hardware BOM (summary)

| Tier | Edge | Access | Backhaul | Power | Capex (UGX) |
|---|---|---|---:|---|---:|
| 0 | L009 / hAP ac3 | 2× EAP225 | 100M fibre/5G | 100W solar | **3.35m** |
| 1 | RB5009 | 6× EAP225 | 100–200M fibre + LTE failover | 2× solar | **6.65m** |
| 2 | RB5009/CCR + 3× L009 | 12× EAP225 + mANTBox + 10× SXTsq | 500M fibre + PtP | 3× solar | **18.7m** |

Indicative unit prices used: L009 ~650k; hAP ac3 ~530k; RB5009 ~950k; EAP225-Outdoor ~400k;
SXTsq Lite5 ~180k; LiteBeam 5AC ~640k; mANTBox 15s ~1.07m; 8-port PoE ~300k; 100W solar kit
~600k. Full line items in `reference_bom.csv`.

**What not to use:** a 2012-era RB951Ui-2HnD as the edge. It is 2.4 GHz-only, 10/100 Ethernet,
single-band, 2×2 with 2.5 dBi antennas. It is fine as a spare AP in a small room, not as the
core of a 400-user hotspot.

---

## 4. Software stack

| Layer | Reference options | Price | Notes |
|---|---|---|---|
| Billing / RADIUS / hotspot | **Tamu WiFi** | UGX 25,000/mo, up to 10 routers, 0% cash vouchers, 1% online | Best fit for Tier 0–1; thermal vouchers, MoMo, SMS, multi-WAN |
| Billing / RADIUS | **NetOS** | Free ≤100 customers; $25/mo ≤500; $49/mo ≤1,000 | Cloud, no public IP, Pesapal/Flutterwave |
| Billing / RADIUS | **Jasiyo** | 3% of hotspot revenue, min KSh 1,000 | Revenue-based; good if you dislike fixed fees |
| Billing / RADIUS | Splynx / ISPCube | Per-subscriber / quote | Tier 2+, PPPoE, invoicing, multi-site |
| Captive portal | Built into the billing platform | Included | Branded, package menu, MoMo push, SMS |
| Vouchers | Thermal printer + batch codes | Printer ~150k | Mixed denominations, agent POS |
| Monitoring | LibreNMS / Zabbix / MikroTik Dude | Free | Uptime, CPU, signal, session count, cap usage |
| Remote access | WireGuard / ZeroTier | Free | Avoid public IP dependence |
| Reconciliation | Spreadsheet or Metabase | Free | Daily float vs sales vs MoMo vs voucher stock |

**Minimum viable software set:** RADIUS/billing + captive portal + MoMo + vouchers + monitoring
+ daily reconciliation. Everything else is optional.

**What "package enforcement" means:** the package must be enforced in the **backend** (RADIUS
profile / RouterOS queue / time-limit / data-limit), not only in the frontend menu. A package
that exists only on the portal is a promise, not a product.

---

## 5. Backhaul

### Legal options (indicative, Nov 2026)

| Provider | Product | Speed | Price (UGX/month) | Notes |
|---|---|---|---:|---|
| MTN | WakaNet/Business Fiber one-off | 60 Mbps | 130,000 | 30 days; free install |
| MTN | WakaNet/Business Fiber one-off | 100 Mbps | 195,000 | 30 days |
| MTN | WakaNet/Business Fiber one-off | 200 Mbps | 295,000 | 30 days |
| MTN | WakaNet/Business Fiber auto-renew | 100 Mbps | 110,000 | 30 days |
| MTN | WakaNet/Business Fiber auto-renew | 200 Mbps | 150,000 | 30 days |
| MTN | WakaNet/Business Fiber auto-renew | 500 Mbps | 300,000 | 30 days |
| Savanna | Business fibre | 50 Mbps | 250,000 | incl. VAT; 1 static IP |
| Savanna | Business fibre | 100 Mbps | 500,000 | incl. VAT |
| Airtel | 5G home broadband | 30 Mbps | 150,000 | unlimited; device ~250,000 |
| Roke / Liquid / CSquared | Wholesale | quote | quote | For agency/ISP wholesale |

**The key comparison:** Maurice's 1.5 TB cap at ~UGX 550k/month (calculator assumption, not a
confirmed invoice) is ~367/GB at full use. A 100 Mbps business fibre line at 110–195k/month has
**no volume cap** at retail and is 3–5× cheaper per month. Agency/wholesale rates will differ,
but the direction is the same. The constraint is not demand; it is the contract. An
agency/wholesale deal converts the grey line into a legal, uncapped (or higher-cap) supply.

### Grey options and why they break

- Residential fibre/5G SIM resale: cheap, unmetered, but violates the ISP's FUP and UCC rules.
- Enforcement now includes equipment seizure and URA import restrictions.
- The technical stack can be identical; the commercial contract is what makes it legal.

### Redundancy

- Dual WAN: fibre primary + LTE/5G secondary, automatic failover.
- CGNAT: if the ISP gives a private IP, use an outbound tunnel (WireGuard) or cloud billing
  that connects out; do not depend on port-forwarding.
- Monitor both WANs and alert on failover.

---

## 6. Power

- Grid is unreliable; a router + 2 APs draw ~20–30 W. A 100 W panel + 50 Ah LiFePO4 + controller
  gives 8–12 h and costs ~UGX 600k installed.
- Use 12/24 V PoE where possible; avoid inverter losses.
- Surge protection on the WAN, PoE and AC sides; grounding.
- Monitor battery voltage and mains status; alert on low battery.
- For Tier 2, one solar kit per site; central monitoring.

---

## 7. Operating model

### Site and radio

- Site survey: height, line of sight, interference, client density, power.
- 5 GHz channel plan in **Block B (5470–5725)** with DFS/TPC; 20/40/80 MHz as appropriate.
- AP placement for capacity, not just coverage; 2.4 GHz for range only, 5 GHz for throughput.
- Limit per-user bandwidth with queues; prioritize interactive traffic.

### Packages and pricing

- Know your cost per GB: backhaul UGX/month ÷ GB/month. At 100 Mbps fibre for 195k and
  1.5 TB, that is ~130/GB; at 868 GB, ~225/GB.
- Add telco fees: 10% operator + UGX 110–120 customer-side per MM transaction. A 500 package
  costs the customer 610–620 and nets 450. A voucher avoids both.
- Design around **yield per GB**, not headline price. Unlimited tiers need a cap or a much
  higher price.
- Keep a price history; package IDs and prices change.

### Compliance and admin

- KYC for subscribers (name, phone, ID where required); data-protection notice.
- Type-approval certificates for every radio model.
- Agency/wholesale contract and revenue-share schedule.
- Daily reconciliation: float, sales, vouchers, MoMo, disbursements.
- Weekly: cap usage, session loss rate, ARPU, churn, stock.
- Monthly: P&L, owner draw policy, compliance checklist.

---

## 8. Gap matrix — reference vs Maurice's reality

### 8.1 Maturity scorecard

Score each area 0–3. The target for a compliant microWISP is 2 everywhere and 3 in licensing,
backhaul, billing and monitoring.

| Area | 0 — absent | 1 — ad hoc | 2 — defined | 3 — managed |
|---|---|---|---|---|
| Licensing | unlicensed reseller | aware, not registered | agency application / contract in progress | agency signed; type approvals; KYC pack |
| Backhaul | resold residential SIM | single capped SIM | business fibre, single WAN | fibre + LTE failover; wholesale/agency |
| Edge | 2.4 GHz, 10/100 | modern router, no QoS | gigabit + queues + RADIUS | redundant core + monitoring |
| Access | one AP | 2–3 APs, mixed | 5 GHz Block B plan | capacity/roaming/DFS plan |
| Billing | manual / cash | portal only | RADIUS enforced | automated + daily reconciliation |
| Vouchers | one denomination | a few denominations | mixed, thermal, agent POS | demand-based stock + batch model |
| Monitoring | none | uptime ping | sessions/cap/CPU | alerts + weekly review |
| Power | none | UPS | solar per site | monitored solar + surge |
| Governance | none | informal | dual approval | audit log + related-party disclosure |

Maurice's current scores, on the evidence: licensing 0, backhaul 1, edge 1, access 2, billing 1,
vouchers 1, monitoring 0, power unknown, governance 0. Re-score after 90 days.

### 8.2 The matrix

| Area | Reference | Maurice today | Gap / risk | Priority |
|---|---|---|---|---|
| **Licensing** | Agency of licensed ISP, or communal/regional licence | Grey reseller; already taken down once; Dec 12 deadline | Existential: equipment seizure, fines, shutdown | **P0** |
| **Edge router** | L009 / RB5009, gigabit, 5 GHz | RB951Ui-2HnD, 2.4 GHz, 10/100 | Throughput/reach ceiling; 2.4 GHz congestion | **P1** |
| **Access points** | 4–6× 5 GHz EAP225/Omada, Block B | Nokia Beacon 1.1 mesh (AC1200, proprietary) | Coverage may be okay; capacity/roaming/hotspot integration weak | P1 |
| **Backhaul** | 100–200 Mbps business fibre at 110–295k | 1.5 TB cap at ~550k; 20 Mbps peak | Cost and cap; 3–5× cheaper legal options exist | **P0** |
| **Billing/RADIUS** | Tamu/NetOS with backend profiles | XenFi frontend; Night Owl not enforced | Product promise vs delivery; revenue leak | **P0** |
| **Vouchers** | Mixed denominations, thermal print, agent POS | Daily Normal only; ~764 left; 500 tier MM-only | 500 tier loses 26–27% to telco; 74-day wait | **P1** |
| **Payments** | MoMo + vouchers + batch/agent float | Per-transaction MM; 10% + 110–120 | Margin leak on small tickets | P1 |
| **Monitoring** | LibreNMS/Zabbix; session accounting; cap alerts | 87% "Lost" sessions; no alerting | Drop-rate complaint; billing/accounting risk | **P0** |
| **Power** | Solar/UPS per site, monitored | Unknown | Outage risk; router uptime 19d suggests okay but no visibility | P2 |
| **Governance** | Dual approval, audit log, no self-purchase | Admin set Night Owl for own benefit | Owner trust; control failure | **P0** |

### What the gap matrix says

1. **The legal/commercial model is the first fix, not the hardware.** The technology is
   cheap and well understood; the licence/agency contract is the existential item.
2. **The backhaul is the second fix.** A 100 Mbps business line at 110–195k changes the unit
   economics more than any router upgrade.
3. **The backend enforcement is the third fix.** Night Owl, the 87% Lost sessions and the
   voucher bottleneck are all "the product is not what the portal says" problems.
4. **Hardware refresh is fourth.** The RB951 is old, but it is not the reason the business
   is losing money; the contract and the package design are.

---

## 9. Corrective roadmap

### 0–14 days (before the UCC deadline)

- Choose the agency route; contact BCC/Fibernet, Savanna, MTN, Airtel or Roke for an agency
  or wholesale term sheet. Register with UCC/KACITA; assemble KYC/data-protection paperwork.
- Stop selling Night Owl until the backend profile exists.
- Fix RADIUS interim accounting and idle timeout; investigate the 87% "Lost".
- Disclose the admin/Night Owl related-party benefit to Maurice; propose reversal.
- Reconcile the 39 GB of no-sale usage.

### 30 days

- Sign the agency/wholesale contract; migrate the backhaul to a business line (100 Mbps
  minimum), keep LTE as failover.
- Order a mixed voucher batch (Daily Normal + Quick Pass + Night Owl + Daily Smart).
- Pilot 2× 5 GHz APs in Block B; measure signal, loss, throughput.
- Deploy solar/UPS if not already; monitor mains/battery.

### 60 days

- Replace the RB951 with an L009/RB5009 edge; add 3–6 EAP225s.
- Migrate billing to Tamu/NetOS with RADIUS; enforce every package in the backend.
- Put LibreNMS/Zabbix + cap/session alerts on the line.
- Rebuild the package mix around yield/GB; set an owner-draw policy.

### 90 days

- Add a second site or PtP link if demand justifies it; central RADIUS/monitoring.
- Formalise the monthly compliance pack: licence/agency, type approvals, KYC, QoS, complaints.
- Review capex against the reference BOM; standardise on one router/AP family.

---

## 10. Budget frame

| Scenario | Capex (UGX) | Monthly software | Monthly backhaul | Notes |
|---|---:|---:|---:|---|
| Compliance + fix (Tier 0) | 3.0–4.0m | 25k | 110–195k | Keep existing APs where usable |
| Growth (Tier 1) | 6.0–8.0m | 25–50k | 150–295k | 6 APs, RB5009, solar |
| Multi-site (Tier 2) | 16–22m | 50–100k | 300–595k | PtMP/PtP, 3 sites |

These are indicative and exclude working capital (voucher stock, float) and owner drawings.

---

## 11. Sources

**Regulation**
- UCC, *UCC, Industry Consult on Public Wi-Fi Hotspot Operations* (27 Oct 2026) —
  https://www.ucc.co.ug/ucc-industry-consult-on-public-wi-fi-hotspot-operations/
- Radio Sapientia, *UCC Sets December 12 Deadline for Illegal Wi-Fi Hotspot Operators* (26 Nov
  2026) — https://www.radiosapientia.com/2026/11/27/ucc-sets-december-12-deadline-for-illegal-wi-fi-hotspot-operators-to-regularise-businesses/
- Pulse Uganda, *Over 4,500 WiFi providers rush to register* —
  https://pulse.ug/story/uganda-wifi-providers-licensing-ucc-deadline-2026111517375025991
- Mulengera News, *Under UCC Coordination, Wi-Fi Hotspot Operators Get New Business
  Opportunities* — https://mulengeranews.com/under-ucc-coordination-wi-fi-hotspot-operators-get-new-business-opportunities-as-major-internet-providers-open-doors-to-partnerships/
- The Independent, *UCC orders unlicensed WiFi hotspot operators to shut down* (14 Oct 2026) —
  https://independent.co.ug/ucc-orders-unlicensed-wifi-hotspot-operators-to-shut-down
- Kikubolane, *Uganda sets fees for public Wi-Fi hotspot operators* (24 Nov 2026) —
  https://kikubolane.com/2026/11/24/uganda-sets-fees-for-public-wi-fi-hotspot-operators
- UCC, *License Application Requirements for the New Telecom Licenses* —
  https://www.ucc.co.ug/wp-content/uploads/2023/10/LICENSE-APPLICATION-REQUIREMENTS-FOR-THE-NEW-TELECOM-LICENSES.pdf
- UCC, *Description of Telecom Licenses and Authorisations* —
  https://ucc.co.ug/wp-content/uploads/2023/10/DESCRIPTION-OF-TELECOM-LICENSES-AND-AUTHORISATIONS.pdf
- UCC, *Type Approval Application* (fees) — https://ucc.co.ug/type-approval-application
- UCC, *Guidelines for the Utilisation of the 5 GHz Band* (April 2022) —
  https://ucc.co.ug/wp-content/uploads/2023/10/UCC-Guidelines-for-the-Use-of-5GHz-Band-in-Uganda.pdf

**Backhaul and pricing**
- MTN Uganda, *WakaNet / Business Fiber* — https://mtn.co.ug/helppersonal/mtn-wakanet-fiber
- MTN Uganda, *Mobile Money Tariffs* — https://www.mtn.co.ug/tariffs/mobile-money-tariffs/
- Savanna Fibre, *Business* — https://savannafibre.com/business/
- Airtel Uganda, *5G* — https://www.airtel.co.ug/5g
- Roke Telkom, *Business / Wholesale* — https://business.roketelkom.co.ug/

**Software**
- Tamu WiFi, *Hotspot & ISP billing* — https://tamu-wifi.com/wifi-billing-system-uganda
- NetOS, *Hotspot billing Uganda* — https://micronet.africa/hotspot-billing-uganda
- Jasiyo, *Pricing* — https://jasiyo.com/pricing

**Hardware**
- MikroTik L009UiGS-2HaxD — https://mikrotik.com/product/l009uigs_2haxd_in
- MikroTik hAP ac3 — https://mikrotik.com/product/hap_ac3
- MikroTik RB5009UG+S+IN — https://mikrotik.com/product/rb5009ug_s_in
- MikroTik SXTsq Lite5 — https://mikrotik.com/product/RBSXTsq5nD
- MikroTik mANTBox 15s — https://mikrotik.com/product/RB921GS-5HPacD-15S
- MikroTik RB951Ui-2HnD — https://mikrotik.com/product/RB951Ui-2HnD

---

## 12. Caveats

- **Prices are indicative Kampala retail, November 2026.** Re-quote before budgeting; UGX
  hardware prices move with exchange rates and stock.
- **Regulatory details are evolving.** UCC's deadline, fees and agency guidelines are being
  negotiated; confirm the current position with UCC and KACITA before signing anything.
- **The BOM is a reference, not a procurement list.** A site survey, power audit and spectrum
  check come first.
- **This is not legal advice.** The agency contract, KYC/data-protection obligations and
  type-approval status should be reviewed by the ISP's counsel and UCC.
