# European Union · v4

[Parts and prices](bom.csv) · [Metric cut list](cortes.csv) · [Small DXF](../../hardware/cortes.dxf) · [Large DXF](../../hardware/cortes_grande.dxf)

**Stationary water tests only.** This prototype is not a medical device. No conformity assessment under the EU Medical Device Regulation (EU) 2017/745 has been performed. The CE marking on the external adapter does not cover the assembled cooler. Do not use it for medicines, specimens or transport. Both sizes fail the drop and jammed hinge checks. MDR text at `https://eur-lex.europa.eu/eli/reg/2017/745/oj/eng`.

## Budget on 2026-12-13

| Size | EUR | USD | Cap EUR | Cap USD | Within cap? |
|---|---:|---:|---:|---:|---|
| B small | 179.53 | 194.26 | 110.91 | 120 | No |
| A large | 204.39 | 221.15 | 152.50 | 165 | No |

ECB reference on Friday 2026-12-11, EUR 1 = USD 1.0820, from `https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261211.pdf`. Divide USD units by 1.0820 and round to four decimals before multiplying. Compare unrounded totals. The BOM combines German, Spanish and Italian listings, including Reichelt and Leroy Merlin. German DigiKey net prices use a 1.19 multiplier for this estimate. Other regional rows use displayed consumer prices. Varnish costs EUR 12.99 per 750 mL. Check destination tax, stock and minimum orders. The ESP32 and LM2596S listings showed no stock and the latter is a starting price.

EC reference lines retain Ecuador benchmarks such as the specific TEC kit pending a local match. Allowances link to the original estimates and total EUR 14.83 for B and 18.44 for A. No binding quote is available. Costs allocate 14% / 22% of one sheet and fractional spools. Freight, duties, labour, tools, battery and USB-C are excluded.

## Workshop

Use 2500 × 1250 × 9 mm plywood. Filter by B or A. The [small](../../hardware/planos/planos_enfriador_3d.pdf) and [large](../../hardware/planos/planos_grande.pdf) drawings retain the original 9 mm geometry. Outer wood dimensions are 298 × 198 × 208 and 338 × 292 × 228 mm respectively. Maintain 140 × 100 × 110 and 176 × 134 × 130 chambers before lining. The larger sheet changes nesting only. Allow for kerf and keep floor face grain along depth and belt bridge grain along its span.

Coordinates start at panel bottom left. Triples are hole center X, Y and diameter. Four values give lower left X, Y, width and height. Read the back through the front. Use glued and screwed butt joints. Check coating adhesion on a coupon, prepare bond faces, seal edges, and allow clearance for round screw heads. Verify thickness and grade before cutting. No finger joints are present. If adding them, match finger depth to measured thickness and test slots with cutter compensation. For a different gauge follow the [thickness corrections](../us-ca/README.md). Recheck strength and weight with the chosen plywood.

## Supply and storage

Use an external CE-marked GSM60A12-P1J for 230 V 50 Hz with a grounded Schuko to C13 lead and C14 inlet. Keep protective earth intact. Verify the label, 12 V DC 5 A center-positive output and 5.5 × 2.1 mm fit against `https://www.meanwell.com/Upload/PDF/GSM60A/GSM60A-SPEC.PDF`. Keep mains outside the enclosure. Confirm the DC switching rating of the thermal cutoff, fuse coordination, wiring and board pinout before use. Vehicle protection remains unverified.

B has no packs in the total. A includes both racks and two imported +5 °C OM05P packs allocated from a USD 200 case of 50. The alternative after TOTAL is a full eight-pack of BigDean 200 mL rigid blocks at EUR 15.33. Add to B or replace the PCM row in A. Check the seller's minimum order.

Fit one 150 × 80 × 20 mm block per 160 × 23 × 130 pocket, with two [PETG stops](../../hardware/3d_print/stl/separador_gel.stl) set 152 mm apart per pocket. Use foam shims and preserve the 4 mm barrier. Verify clearance when frozen. A keeps its chamber. B needs the narrow tray and guides, leaving 140 × 70 × 110. Omit the aluminum link for ice blocks. For a closed lid, 30 °C ambient and 220 mL water initially at 6 °C the [model](../../simulation/mercado.py) estimates 13:08 for B and 10:25 for A (min:s) with blocks at −18 °C. Solid +5 °C PCM gives 10:46 and 07:20 respectively with the optional aluminum link on B. Measure individual temperatures. A safe mean cannot rule out local freezing.
