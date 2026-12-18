# Enfriador de medicamentos Peltier · Peltier medicine cooler

![MIT · ESP32 · 13 STL · BLE + Wi-Fi](assets/badges.svg)

**[Explorar en español / Explore in English](https://luisviera6-bt.github.io/enfriador-medicamentos-peltier/)** · **[Kit completo / Complete kit (.zip)](https://github.com/luisviera6-BT/enfriador-medicamentos-peltier/archive/refs/heads/main.zip)** · **[13 piezas / 13 parts (.zip)](https://luisviera6-bt.github.io/enfriador-medicamentos-peltier/assets/enfriador-peltier-stl-pack.zip)**

<img align="right" width="300" src="assets/cooler.svg" alt="Versión B · Compact · 298 × 198 × 208 mm">

**ES** · Construye una caja térmica de madera, imprime las piezas y observa la temperatura desde tu celular. El kit completo incluye planos, firmware, costos y simulaciones. Para imprimir, basta el paquete de 13 modelos con guía y lista de cantidades.

**EN** · Build an insulated plywood cooler, print the fittings and watch the temperature on your phone. The complete kit includes drawings, firmware, costs and simulations. For printing alone, download the 13 models with their guide and quantity list.

<br clear="right">

> [!WARNING]
> **Solo agua en banco fijo.** Prototipo sin certificación médica. El [protocolo](docs/protocolo-ensayo-60min.md) usa 220 mL de agua. Las cifras térmicas son simuladas y falta validarlas físicamente. Ambas cajas fallan en los cálculos de caída de 0,8 m y bisagra bloqueada. No transportar ni conservar medicamentos, vacunas o muestras.
>
> **Stationary water tests only.** This prototype has no medical certification. The protocol specifies 220 mL of water. Thermal predictions await bench measurements. Both designs fail the 0.8 m drop and jammed-hinge calculations. Never use either for medical storage or transport. [Informe estructural / Structural report (PDF)](docs/informe_verificacion_esfuerzos.pdf) · [Seguridad / Safety](SECURITY.md)

## Elige el tamaño / Choose a size

| Versión / Version | Exterior (mm) | Cámara / Chamber (mm) | Uso de ensayo / Test geometry | Base USD | Archivos / Files |
|---|---|---|---|---:|---|
| B · Compacta / Compact | 298 × 198 × 208 | 140 × 100 × 110 | Viales con agua / Water-filled vials | **119.40 ≤ 120** | [PDF](hardware/planos/planos_enfriador_3d.pdf) · [DXF](hardware/planos/planos_enfriador_3d.dxf) · [Cortes / Cuts](hardware/cortes.dxf) · [BOM](costs/bom_pequena.csv) |
| A · Grande / Large | 338 × 292 × 228 | 176 × 134 × 130 | Gradillas de 30 tubos de sangre / 30-place blood sample racks, 13 × 75 or 13 × 100 mm | **146.07** | [PDF](hardware/planos/planos_grande.pdf) · [DXF](hardware/planos/planos_grande.dxf) · [Cortes / Cuts](hardware/cortes_grande.dxf) · [BOM](costs/bom_grande.csv) |

**ES** · B deja USD 0,60 de margen en el presupuesto comunitario de USD 120. Son estimaciones de Ecuador con materiales prorrateados. Comprar formatos completos eleva B a USD 183,81 y A a USD 391,82. [USB-C PD](docs/opcion_usb_c.md) añade USD 21,34 sin batería ni cable.

**EN** · B leaves USD 0.60 in the USD 120 community budget. Ecuador estimates split material costs across builds. Full packs bring B to USD 183.81 and A to USD 391.82. Optional USB-C PD adds USD 21.34 before battery and cable. [Cost assumptions / Cálculos](docs/costos_v4.md)

### Compras y madera / Shopping and plywood

- [LATAM · Ecuador](regional/latam/README.md) — Triplex de 9 mm / 9 mm plywood
- [EE. UU. y Canadá / US and Canada](regional/us-ca/README.md) — 11/32″ or 3/8″ · [Cortes / Cuts](regional/us-ca/cortes.csv)
- [Unión Europea / European Union](regional/eu/README.md) — 2500 × 1250 × 9 mm · [Cortes / Cuts](regional/eu/cortes.csv)

## Cómo funciona / How it works

```mermaid
flowchart LR
  AC["110 V AC → 12 V adapter"] --> DC["Protected DC / CC protegida"]
  CAR["12 V vehicle / vehículo"] --> DC
  PD["USB-C PD optional / opcional"] --> DC
  DC --> REG["LM2596 · 5 V"] --> ESP["ESP32 · BLE + Wi-Fi"]
  DC --> DRIVER["XL4015 + MOSFET"]
  ESP --> DRIVER
  DRIVER --> TEC["TEC1-12706"]
  DC --> FAN["Ventiladores continuos / Always-on fans"]
  S["3 NTC + DS18B20"] --> ESP
  ESP <--> PHONE["Celular / Phone control · Sin pantalla / No onboard display"]
```

1. [Armado / Assembly](docs/guia-armado.md) · [Impresión / Printing](hardware/3d_print/PRINT_GUIDE.md) · [Conexiones / Wiring](hardware/conexiones.md) · [Esquema / Diagram](hardware/electrico.svg)
2. [Firmware ESP32](firmware/esp32_ble_wifi/) · [Configuración / Setup](docs/protocolo-ble-wifi.md) · [Control móvil / Phone controller](https://luisviera6-bt.github.io/enfriador-medicamentos-peltier/controller.html)
3. [Protecciones / Safeguards](docs/control-y-seguridad.md) · [Ensayo / Bench test](docs/protocolo-ensayo-60min.md) · [Registro / Log sheet](tests/plantilla_ensayo_60min.csv) · [Simulación / Simulation](simulation/)
4. [Mapas de von Mises / Stress maps](docs/img/esfuerzos/) · [Análisis / Analysis](docs/informe_verificacion_esfuerzos.md) · [Resultados / Results B](hardware/analisis/resultados.csv) · [A](hardware/analisis/resultados_grande.csv)

## Diez ejemplos térmicos / Ten temperature examples

**ES** · Rangos ilustrativos para simular cargas con agua. Confirma la presentación, etiqueta y protocolo del laboratorio. El selector no programa el ESP32. Solo hay una banda regulada de 2–8 °C.

**EN** · These examples are for water simulations. Check the specific formulation, label and laboratory protocol. The selector sends no commands. The only regulated band is 2–8 °C.

| Ejemplo / Example | °C | Límites / Limits |
|---|---:|---|
| Insulina / Insulin | 2–8 | Sin abrir, según etiqueta / Unopened, if labeled |
| [Vacunas / Vaccines](https://www.cdc.gov/vaccines/hcp/imz-best-practices/storage-handling-immunobiologics.html) | 2–8 | Solo refrigeradas / Refrigerated products only |
| Sangre total / Whole blood | 2–6 | Sin modo compatible / No compatible mode |
| Plasma o suero refrigerado / Chilled plasma or serum | 2–8 | Depende del análisis / Assay dependent |
| [Epinefrina / Epinephrine](https://www.dailymed.nlm.nih.gov/dailymed/fda/fdaDrugXsl.cfm?setid=7560c201-9246-487c-a13b-6295db04274a&type=display) | 20–25 | Ejemplo de autoinyector, sin frío / Auto-injector example, no cooling |
| Hormona de crecimiento / Growth hormone | 2–8 | Comprobar plazo tras abrir / Check in-use period |
| Biológicos e interferón / Biologics and interferon | 2–8 | Según fórmula / Formulation dependent |
| Colirios termolábiles / Heat-sensitive eye drops | 2–8 | Revisar tras abrir / Recheck after opening |
| Antibióticos reconstituidos / Reconstituted antibiotics | 2–8 | Solo si se exige frío / Only if refrigeration required |
| Reactivos de diagnóstico / Diagnostic reagents | 2–8 | Consultar lote / Check lot instructions |

[Gel y PCM / Passive cooling](docs/autonomia_pasiva.md) · Separar los acumuladores del recipiente de agua. / Keep packs apart from the water container.

## 13 modelos imprimibles / 13 printable models

Las cantidades corresponden a cada lote. Elige las piezas de tu variante según la [guía / print guide](hardware/3d_print/PRINT_GUIDE.md). Quantities are per batch. Choose the parts for your build.

| Pieza / Part (STL) | Material | Cant. / Qty | mm | g / lote · batch |
|---|---|---:|---|---:|
| [Rejilla de entrada / Intake grille](hardware/3d_print/stl/panal_entrada.stl) | PETG | 1 | 100 × 100 × 2 | 11.2 |
| [Rejilla de escape / Exhaust grille](hardware/3d_print/stl/panal_escape.stl) | PETG | 2 | 40 × 100 × 2 | 9.46 |
| [Nicho de 12 V / 12 V socket recess](hardware/3d_print/stl/nicho_12v.stl) | PETG | 1 | 44 × 28 × 12 | 6.37 |
| [Bandeja de viales / Vial tray](hardware/3d_print/stl/bandeja_viales.stl) | PETG | 1 | 122 × 88 × 9 | 55.33 |
| [Puño del asa / Handle grip](hardware/3d_print/stl/puno_asa.stl) | TPU | 1 | 92 × 32 × 10 | 24.05 |
| [Junta del bloque frío / Cold block gasket](hardware/3d_print/stl/junta_bloque_frio.stl) | TPU | 1 | 72 × 52 × 2 | 2.76 |
| [Esquinero / Corner guard](hardware/3d_print/stl/esquinero.stl) | TPU | 8 | 36 × 36 × 36 | 103.76 |
| [Pata / Foot](hardware/3d_print/stl/pata.stl) | TPU | 4 | 40 × 40 × 20 | 154.88 |
| [Bandeja pasiva / Passive tray](hardware/3d_print/stl/bandeja_pasiva.stl) | PETG | 1 | 122 × 64 × 9 | 33.39 |
| [Gradilla 13 × 75 / Tube rack 13 × 75](hardware/3d_print/stl/rack_grande_13x75.stl) | PETG | 1 | 148 × 124 × 50 | 179.81 |
| [Gradilla 13 × 100 / Tube rack 13 × 100](hardware/3d_print/stl/rack_grande_13x100.stl) | PETG | 1 | 148 × 124 × 75 | 249.19 |
| [Guía del tabique / Divider guide](hardware/3d_print/stl/guia_tabique.stl) | PETG | 2 | 138 × 9 × 5 | 8.76 |
| [Separador de gel / Gel spacer](hardware/3d_print/stl/separador_gel.stl) | PETG | 4 | 80 × 20 × 2 | 9.55 |

## Desarrollo local / Local preview

Ejecuta desde la raíz y abre [localhost](http://localhost:8000/). / Run from the project root and open the local page.

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

<details>
<summary>Regenerar archivos de ingeniería / Regenerate engineering files</summary>

Usar Python 3 con ezdxf, manifold3d, trimesh, numpy, scipy, matplotlib, cairosvg, pymupdf, reportlab y fuentes DejaVu Sans. Ejecutar desde la raíz en este orden.

```sh
python3 -B costs/generar_grande.py
python3 -B simulation/simulacion.py
python3 -B simulation/grande.py
python3 -B simulation/usb_c.py
python3 -B simulation/autonomia_pasiva.py
python3 -B simulation/mercado.py
python3 -B hardware/madera/generar_madera.py
python3 -B hardware/madera/regionales.py
python3 -B hardware/3d_print/generar_piezas_3d.py
python3 -B hardware/3d_print/verificar_stl.py
python3 -B hardware/planos/generar_planos.py
python3 -B hardware/analisis/verificar.py
python3 -B hardware/analisis/informe.py
python3 -B tests/verificar_versiones.py
python3 -B tests/verificar_regiones.py
```

Si cambia la geometría, revisar las cotas de las ilustraciones, los consumos y el texto del informe. La aplicación no sustituye el registrador independiente.

</details>

## Licencia / License

[MIT License](LICENSE) · Copyright (c) 2026 Luis Viera · [luisviera6-BT](https://github.com/luisviera6-BT)
