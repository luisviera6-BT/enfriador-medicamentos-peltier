# Presupuesto y capacidad térmica · 2026-12-13

## A · Grande con dos racks y dos acumuladores

[BOM grande](../costs/bom_grande.csv) generada con [cantidades específicas](../costs/generar_grande.py) y las mismas fuentes de la pequeña. Precios de referencia del 13 de diciembre de 2026. Kit TEC1-12706 con ambos disipadores y ventilador caliente de 90 por USD 15 en `https://electronicsecuador.com/product/kits-de-celda-peltier/`. Las referencias heredadas requieren reconfirmación. Solo costo de materiales.

| Grupo | USD |
|---|---:|
| Frío y regulación | 24,80 |
| Control y sensores | 28,12 |
| Fuente, toma y protecciones | 29,36 |
| Caja, herrajes, impresión y dos PCM | 63,7924 |
| **Total sin batería ni USB-C** | **146,0724** |

Margen teórico de USD 18,9276 frente a 165. Seis provisiones por USD 19,95 incluyen cuatro M4 largos y mayor longitud de cinta y sellos. El resto suma USD 126,1224. Los rectángulos de madera suman 0,579412 m² antes de vaciar. Se reserva 22 % de plancha (0,655 m²), 0,44 m² de XPS de 40 equivalente para laminar y ajustar, 510 g PETG y 300 g TPU con margen. Los dos PCM se cargan a USD 8 de un paquete de 50 por 200. Sin bolsas, USD 138,07. La opción USB-C suma 21,34, hasta 167,41 con PCM y sin banco ni cable.

**Una compra individual supera el tope.** Tablero y dos bobinas completos llevan a USD 199,82 incluso prorrateando PCM. Con el paquete de 50 se llega a USD 391,82 antes de otros redondeos y envíos. Compartir cortes, bobinas y acumuladores o adquirir retales y bolsas sueltas cotizadas. Imprimir solo el rack largo ahorra unos USD 3,60 netos de PETG por unidad. No recortar protecciones ni asumir un mínimo comercial.

### Balance térmico a 30 °C

Ejecutar [grande.py](../simulation/grande.py). Modelo por segundo de [simulacion.py](../simulation/simulacion.py), tapa cerrada, sin sol, dos huecos rellenos de XPS y 220 mL equivalentes de agua inicialmente a 30 °C. Para 30 tubos de ensayo de 5 mL, el caso de 150 mL entra a 70 min 46 s. La carga común de comparación no fija el llenado de los tubos. Capacidad 1479,6 J/K con 250 J/K adicionales supuestos por rack y tubos y 80 J/K más al duplicar el kit.

Conductancia de pared U(d) = 1/(d/0,033 + 0,009/0,13) con d en metros. Planos medios aproximados de 216 × 204 × 170. Caras laterales 40 y 31 de XPS, demás caras calculadas con 40 incluso donde hay 70 para penalizar alojamientos y rebajes. Con suplemento de 0,035 W/K se obtiene UA 0,22254 W/K. Resistencias caliente y fría de 0,38 y 1,30 K/W por conjunto. A 6 °C el kit elegido extrae 6,84 W frente a 5,34 W de pared y 0,70 W interiores. Histéresis 5–7 °C, equilibrio indicado a corriente continua sin corte. COP del TEC a 6 °C, energía y pico en bus con control, ventilación y convertidor.

| Alternativa | A por TEC | COP | Equilibrio °C | Hasta 8 °C | Wh primera hora | Pico W |
|---|---:|---:|---:|---:|---:|---:|
| 12706 | 2,5 | 0,322 | 6,71 | 129 min 23 s | 23,58 | 24,42 |
| 12706 | 2,8 | 0,295 | 5,33 | 98 min 32 s | 28,19 | 29,16 |
| **12706** | **3** | **0,277** | **4,56** | **88 min 12 s** | **31,53** | **32,56** |
| 12706 | 3,5 | 0,231 | 3,15 | 74 min 25 s | 40,81 | 41,93 |
| 12710 estimado | 4 | 0,186 | 7,35 | 139 min 18 s | 34,97 | 35,85 |
| 12715 estimado | 4 | 0,088 | 12,43 | Sin entrada | 25,97 | 26,48 |
| 2 × 12706 | 2,5 | 0,322 | 0,83 | 41 min 24 s | 44,32 | 47,06 |
| 2 × 12706 | 3 | 0,277 | −1,75 | 34 min 13 s | 57,33 | 63,12 |

Se eligen 3 A, el menor ajuste probado de un solo kit que alcanza el corte de 5 °C. A 3,5 A se ahorran unos 14 min con 9,28 Wh más en la primera hora. Duplicar exige otra bahía y al menos USD 24,80 más, hasta 170,87 antes de rediseñar alimentación y control. A 3 A dobles se rebasa la fuente de 60 W. La cascada requiere que la etapa caliente bombee también la potencia de la fría. Se descarta para este salto y disipador por carga adicional, sin cotización ni curva de conjunto. Referencia de cálculo de cascadas en `https://thermal.ferrotec.com/technology/thermoelectric-reference-guide/thermalref12/`.

12710 y 12715 son sensibilidades geométricas a 4 A con el mismo disipador, sin ficha de lote ni precio confirmado. Se supone igual coeficiente Seebeck, resistencia eléctrica 2/k y conductancia 0,55 k, con k igual a 10/6 o 15/6. A corriente limitada penaliza la conducción inversa. No se estima su óptimo con fuente y disipación mayores.

Con el elegido, 11,08 °C al minuto 60, 251,85 Wh en ocho horas y aproximadamente 5–7 °C entre las horas 3 y 8. Con resistencias de 0,55 y 1,80 K/W el equilibrio pasa a 8,70 °C y **falla**. Verificar cada tubo con agua, gradientes, recirculación y temperatura ambiente. Con dos PCM inicialmente sólidos a +5 °C y acoplamiento del [modelo pasivo](autonomia_pasiva.md), entrada en 66 min 39 s, 8,88 °C a la hora y 238,31 Wh en ocho horas. No incluye energía externa de preparación.

## B · Pequeña

La [lista de materiales](../costs/bom.csv) incluye precios en USD, URL por artículo y fecha de consulta. Cada subtotal suma sus renglones. El total base consta en la columna `TOTAL_base_usd` del subtotal Caja. El grupo opcional se contabiliza aparte.

| Grupo | USD |
|---|---:|
| Frío y regulación | 24,80 |
| Control y sensores | 28,12 |
| Energía y protecciones | 29,36 |
| Madera, aislante, herrajes e impresión | 37,1154 |
| **TOTAL sin batería** | **119,3954** |

**No hay oferta cerrada por USD 120.** Los precios de referencia suman 103,3454 y las cinco provisiones sin precio confirmado suman 16,05. El margen es de 0,6046. Los importes publicados no siempre aclaran IVA, existencias ni mínimos de venta. No se incluyen fletes, herramientas, electricidad del taller, instrumentos ni trabajo. La fuente externa y el cable del vehículo sí están incluidos. Si se exige comprar desde cero, solo sustituir las fracciones de triplex y filamento por una plancha y dos bobinas sube el cálculo a 183,81. Aún faltaría redondear barniz, PE y espuma a los formatos disponibles. No se ha demostrado un mínimo comercial ni la conservación real.

## Base de precios

- Pro Electronics ofrece por 15 el conjunto con TEC, pasta, tornillos, aislante local, dos disipadores y ventilador de 90 mm. Evita comprar el TEC suelto de 5 y dimensionar un disipador sin referencia. Se incorpora un ventilador frío aparte. Fuente del kit en `https://electronicsecuador.com/product/kits-de-celda-peltier/`.
- El tablero de 2,44 × 1,22 m a 32,11 se carga al 14 % por equipo, 0,417 m² para 0,373 m² de rectángulos antes de vaciar. Es una hipótesis de corte compartido. El XPS de 40 mm, el film y la cinta usan precios unitarios de materiales del rubro NAL050 de CYPE Ecuador, sin instalación. El consumo de filamento incluye margen hasta 105 g PETG y 300 g TPU. No equivale a una tarifa de servicio de impresión.
- Las provisiones cubren LED y consumibles, protección vehicular discreta con corte, fijaciones menores, cinta cosida con topes y adhesivos con burlete. Solicitar precios y ensayos antes de comprar. Como contraste, el módulo comercial de desconexión de `https://www.grupoelectrostore.com/producto/modulo-de-carga-automatica-y-control-de-bateria-xh-m609/` cuesta 13,99 por sí solo. Sustituir la provisión de 6 por ese módulo ya daría 127,39 sin las otras protecciones de esa partida. No se propone integrarlo en la carcasa.
- Confirmar encapsulado y aislamiento de la fuente, calibre y corriente admisible del cable, conectores, fusibles y corte térmico en CC, tolerancia de los ventiladores al bus, geometría de bisagras y resistencia de las cintas. Un valor publicado para CA no acredita servicio en CC. Si hacen falta sustituciones, volver a cotizar. Las URL de referencia no certifican compatibilidad.

## Comparación térmica

[Programa](../simulation/simulacion.py) y [serie de 61 muestras](../simulation/curvas_110v_12v.csv). Tapa cerrada, interior y 220 mL de agua inicialmente a 30 °C, bus a 12 V. Cada TEC tiene disipación y regulación independientes a 3 A. El segundo es una alternativa teórica que exige otra bahía, no cabe en estos cortes.

| TEC | R caliente / fría K/W | Equilibrio continuo °C | COP a 6 °C | Entrada a 8 °C | °C al minuto 60 | Wh CC en 1 h | Pico W |
|---|---|---:|---:|---:|---:|---:|---:|
| 1 | 0,38 / 1,30 | 0,73 | 0,277 | 58 min 41 s | 7,78 | 31,69 | 32,35 |
| 1 | 0,55 / 1,80 | 5,06 | 0,185 | 102 min 07 s | 12,16 | 32,33 | 32,77 |
| 2 | 0,38 / 1,30 | −4,57 | 0,277 | 26 min 49 s | 6,42 | 53,58 | 63,12 |
| 2 | 0,55 / 1,80 | −0,19 | 0,185 | 40 min 10 s | 6,30 | 60,92 | 64,44 |

El equilibrio continuo supone encendido permanente. Para calcular tiempo y energía se corta a 5 °C y rearma a 7 °C, con conducción incluso en pausa. Se extiende a cuatro horas para buscar la primera entrada. En la primera hora un TEC nominal demanda hasta 2,70 A del bus, disipa hasta 38,02 W y requiere 36,01 Wh de red en la primera hora. El doble excede los 60 W de la fuente, además de añadir al menos 24,80 por el segundo conjunto de frío. Se elige uno y se sacrifica rapidez de bajada.

## Balance reproducible

- Área media aproximada de seis caras con dimensiones de 0,18 × 0,14 × 0,15 m. UA = área / (0,040/0,033 + 0,009/0,13) + 0,035 = 0,14925 W/K. El XPS toma la conductividad del rubro NAL050. La madera, los puentes y la junta son supuestos. El marco térmico reduce el espesor local de XPS y el TEC aporta una vía de fuga explícita.
- Qc = 0,05 I (Tc + 273,15) − I² − 0,55 (Th − Tc). V = 2 I + 0,05 (Th − Tc). Qh = Qc + IV. Tc = T − Rc Qc y Th = ambiente + Rh Qh. COP = Qc / IV. A 6 °C nominales se extraen 6,84 W frente a 3,58 W de paredes y 0,70 W del ventilador interior. Las constantes eléctricas y térmicas provienen del modelo previo y deben ajustarse al lote. Las resistencias de contacto y aire son escenarios sin medir.
- Para n módulos, (4,18 mL + 230 + 80 n) dT/dt = UA (ambiente − T) + 0,7 n − n Qc. Las capacidades adicionales en J/K aproximan envases, bandeja, forro y aluminio. Paso de un segundo. Potencia CC = 2 + n (3 + IV/0,90). Fuente al 88 %. La calculadora agrega 25 % de reserva de potencia y usa 80 % de la batería opcional.
- El modelo de un nodo iguala aire y agua. Una superficie fría puede estar bajo cero aun con lectura central válida. No predice escarcha, gradientes, insolación, cambios de tensión fuera de regulación, bloqueo por aire frío ni aperturas. La curva no acredita 2–8 °C en todos los viales. Preenfriar y contrastar con el [protocolo](protocolo-ensayo-60min.md).

## Permanencia con un TEC

Al ejecutar `python3 -B simulation/simulacion.py` se obtienen también los extremos de las muestras de un minuto desde la hora 3 hasta la 8 y el consumo acumulado desde el arranque a 30 °C.

| R caliente / fría K/W | Mínima °C | Máxima °C | Wh CC en 8 h |
|---|---:|---:|---:|
| 0,38 / 1,30 | 5,00 | 6,99 | 224,85 |
| 0,55 / 1,80 | 5,06 | 5,64 | 264,50 |
| 0,70 / 2,40 | 8,88 | 9,60 | 267,07 |

En el último escenario la carga nunca alcanza 8 °C. Antes de aceptar el kit económico hay que medir ambas resistencias térmicas con las rejillas y la tapa instaladas y registrar los viales extremos. Una cabina más caliente o la recirculación del aire de descarga pueden invalidar el resultado nominal.

## Opción USB-C fuera del límite de USD 120

Referencias unitarias en USD del 2026-12-13. Se requiere una unidad de cada partida.

| Partida | USD | Fuente |
|---|---:|---|
| Trigger HUSB238 Adafruit 5807 | 5,95 | `https://www.adafruit.com/product/5807` |
| XL4015 adicional de 5 A | 4,20 | `https://www.plexylab.com/shop/modulo-regulador-de-voltaje-y-corriente-step-down-dc-dc-ajustable-xl4015-de-5a-2119` |
| OR de diodos ideales Pololu 5398 | 9,95 | `https://www.pololu.com/product/5398` |
| Fusible axial 3 A CC 0251003.MXL | 1,24 | `https://www.digikey.com/en/products/detail/littelfuse-inc/0251003-MXL/700737` |
| **SUBTOTAL_USB_C** | **21,34** | |

Base más estas cuatro partidas, USD 140,7354 (140,74 redondeado). Se aprovechan el nicho y los consumibles de montaje de la base. Faltan confirmar existencias, portes, posibles soportes adicionales y protecciones para operación autónoma. No incluye cable C a C ni power bank. Ver [autonomía y selección](opcion_usb_c.md).
