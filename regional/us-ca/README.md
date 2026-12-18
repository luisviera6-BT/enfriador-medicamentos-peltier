# United States and Canada · v4

[Parts and prices](bom.csv) · [Cut list in inches and mm](cortes.csv) · [Small drawings](../../hardware/planos/planos_enfriador_3d.pdf) · [Large drawings](../../hardware/planos/planos_grande.pdf)

**Water tests on a stationary bench only.** This prototype is not a medical device. No FDA clearance or approval or Health Canada licence is claimed. Do not carry medicines or specimens. Both designs fail the drop and jammed hinge checks. Regulatory background at `https://www.fda.gov/medical-devices/classify-your-medical-device/how-determine-if-your-product-medical-device` and `https://www.canada.ca/en/health-canada/services/drugs-health-products/medical-devices/about-medical-devices.html`.

## Budget on 2026-12-13

| Market and size | USD | CAD | Cap USD | Cap CAD | Within cap? |
|---|---:|---:|---:|---:|---|
| US B small | 222.37 | 319.05 | 120 | 172.17 | No |
| US A large | 243.88 | 349.91 | 165 | 236.73 | No |
| CA B small | 224.65 | 322.32 | 120 | 172.17 | No |
| CA A large | 246.94 | 354.29 | 165 | 236.73 | No |

Choose one market and one size in the BOM. US lines use USD and Canadian lines use CAD. The two baskets use different local prices. ECB reference for Friday 2026-12-11, EUR 1 = USD 1.0820 = CAD 1.5524, from `https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261211.pdf`. Convert source units through EUR, round units to four decimals, then multiply by quantity and sum before rounding for display.

Regional rows use listed prices from suppliers including DigiKey, Home Depot and filament stores. US references in Canada are converted imports. EC references retain Ecuador prices where equivalent parts still need quotes, including the exact TEC kit and XL4015. Allowances link to the original estimates. These amount to USD 16.05 / 19.95 or CAD 23.03 / 28.62 for B / A. Confirm stock, panel grade and kit dimensions. Canadian spruce was listed as unavailable online. The fuse holder price in Canada is for BK/HHC in the related parts list. The US insulation rate uses USD 62.78 per 32 ft², varnish USD 29.98 per US quart. Trim 2 inch XPS to the specified metric thicknesses. Check the zinc hinge geometry and corrosion resistance before substitution.

Totals allocate 14% / 22% of a sheet and fractions of spools. They exclude tax at checkout, freight, duties, labour, tools, battery and USB-C. Small has no packs. Large includes both racks and two imported US savENRG OM05P packs at USD 8 per pair, from a USD 200 case. The optional ULINE S-13376 case after each TOTAL costs USD 26 or CAD 35 for 96. Add it to B or replace the PCM line in A. Use two packs per test.

## Select stock before cutting

Measure a sealed 4 × 8 ft sheet (1219.2 × 2438.4 mm). Match the stock column to one DXF in mm. Use the regional files for cutting. The drawings above show the 9 mm assembly. Dimensions below are outside wood width × depth × height in mm.

| Actual thickness | B small | A large |
|---|---|---|
| 3/8 inch, 9.525 mm, Canadian pricing assumption | [299.575 × 199.05 × 209.05](B_3-8.dxf) | [339.575 × 293.05 × 229.05](A_3-8.dxf) |
| 11/32 inch, 8.73125 mm, US sheathing price | [297.19375 × 197.4625 × 207.4625](B_11-32.dxf) | [337.19375 × 291.4625 × 227.4625](A_11-32.dxf) |

- With d = actual thickness minus 9 mm, add 3d to the width of P01–P03 for two sides and P06. Add 2d to P01 depth and overall height. Keep wall height, side depth and the two clear spans unchanged. Local coordinates start at bottom left. Triples are hole center X, Y and diameter. Four values give lower left X, Y, width and height. Read the back in the same direction as the front.
- Move the P06 left face from 216 (B) or 256 (A) by d. Its right face, hot assembly, vents and socket shift by 2d in X. Shift belt holes and cold bay by d in X. Shift interior origins by d in Y and Z. Check fan clearance and block overlap on a dry fit. Each four-layer bridge stack changes by 4d. Check bolt engagement, webbing gap and liner clearance.
- Use glued and screwed butt joints. No finger joints are cut. A finger joint redesign needs finger depth equal to actual stock thickness, matching slots and a kerf test. Check grain direction and voids. The DXF separates repeated pieces by 25 mm and does not include cutter compensation. For other gauges edit the stock list in the [generator](../../hardware/madera/regionales.py) and run `python3 -B hardware/madera/regionales.py`. Recheck mass, strength and thermal performance for any substitution.

## Power and cold packs

Use the enclosed external GSM60B12-P1J, 120 V 60 Hz, with Qualtek 223051-01 NEMA 1-15P to IEC C7 cord and C8 inlet. Verify 12 V DC, 5 A and center-positive 5.5 × 2.1 mm output. See `https://www.meanwell.com/Upload/PDF/GSM60B/GSM60B-SPEC.PDF`. Check DC interrupt ratings, wiring, board pinout and thermal cutoff before power-up. Keep mains outside. Vehicle protection is unverified.

Use two 160 × 23 × 130 mm pockets, external to the large chamber. Small requires the narrow tray and guides, reducing the chamber to 140 × 70 × 110. Keep a continuous 4 mm barrier. For ULINE print four [PETG stops](../../hardware/3d_print/stl/separador_gel.stl), two per pocket set 129 mm apart with foam behind them. Omit the aluminum link for gel. Check frozen thickness and lid fit. Never force a pouch. At 30 °C with lid closed and 220 mL of water initially at 6 °C, the [model](../../simulation/mercado.py) gives B / A 10:50 / 09:09 min:s with gel at −18 °C and 10:46 / 07:20 with solid +5 °C PCM and the optional aluminum link on B. These are estimates of mean temperature. Check local temperatures independently.

### Sourcing check

A US TEC1-12706 kit with a fan was listed at USD 25.05 on 2026-12-13 at `https://business.walmart.com/ip/Thermoelectric-Peltier-12V-Semiconductor-Refrigeration-Machine-DIY-Radiator-Air-Cooling-Module-Fa/6007538890`. Substitution would add USD 10.05 to either US estimate before any rework. The listing does not confirm the required 120 × 100 heat sink, 60 × 40 cold block and 90 mm fan. Keep the reference geometry until the supplier confirms the stack.
