# Evolución del prototipo

| Magnitud | v3 histórica | v4 pequeña | v4 grande |
|---|---:|---:|---:|
| USD base sin batería ni USB-C | 516 estimados | 119,40 | 146,07 |
| Tope USD | — | 120 | 165 |
| Masa cargada estimada kg | 5,478 | 3,969 | 6,057 |
| Filamento de taller g | 3208,8 | 367,81 | 741,48 |
| Tiempo a 14 g/h | 229,3 h | 26,27 h | 52,96 h |
| Madera o carcasa mm | 400 × 194,8 × 200,8 | 298 × 198 × 208 | 338 × 292 × 228 |
| Cámara nominal mm | — | 140 × 100 × 110 | 176 × 134 × 130 |
| Volumen bruto L | 2,80 | 1,54 | 3,07 |
| TEC | 2 en serie a 1,5 A | 1 a 3 A | 1 a 3 A |
| Hasta 8 °C desde 30 °C con 220 mL sin bolsas | 38 min 18 s | 58 min 41 s | 88 min 12 s |
| Equilibrio continuo °C | — | 0,73 | 4,56 |
| Wh CC en la primera hora | — | 31,69 | 31,53 |

Los dos precios v4 son prorrateados. En la grande incluyen dos PCM y los dos racks. Montado con rack largo y bolsas, el equipo lleva 561,67 g impresos. El corto queda fuera de la masa de cálculo. La pequeña base lleva una bandeja. Tablero, bobinas y en A paquete completo de PCM elevan los importes a USD 183,81 para B y 391,82 para A. Ninguna tiene validación de transporte. [BOM A](../costs/bom_grande.csv) · [BOM B](../costs/bom_pequena.csv) · [Verificación](informe_verificacion_esfuerzos.md).

El valor histórico se reconstruye con UA 0,22 W/K, resistencia caliente 0,35 y fría 0,65 K/W y capacidad adicional de 13,5 J/K. Cambian las hipótesis de masa térmica, disipación y ventilación. Para aislar el efecto de duplicar el módulo ver la [comparación con parámetros comunes](costos_v4.md). Ambas versiones carecen de validación de caída. La v4 reduce el volumen, requiere trabajo de carpintería y conserva el control móvil. La diferencia de precios compara estimaciones con bases de compra distintas.

## Grande con opciones y reserva

Con ambos PCM acondicionados a +5 °C se calculan 66 min 39 s hasta 8 °C y 7 min 20 s al corte desde 6 °C. La opción PD lleva la base a USD 167,41 y demanda 35,20 W medios en conservación sin bolsas. Ver [autonomía](opcion_usb_c.md).

## Pequeña con entrada USB-C opcional

El kit de alimentación añade USD 21,34 a la v4, hasta USD 140,74 sin banco ni cable USB-C. Se mecaniza el PETG existente, sin cambiar el lote de impresión ni el corte de madera. La masa y los factores de seguridad publicados corresponden a la base. Pesar de nuevo con placas y soportes. Se mantiene un TEC a 3 A. A 30 °C la conservación simulada requiere 27,40 W en el bus y 31,00 W en el puerto. Con carga preenfriada se estiman 1,97–2,03 h con 20 000 mAh y 2,67–2,74 h con 27 000 mAh. Ver [condiciones y arranque](opcion_usb_c.md).

## Pequeña con reserva pasiva

La [variante con PCM](autonomia_pasiva.md) conserva el cuerpo y ocho pasos Ø27. La reserva central baja de 1,540 a 1,078 L (−30 %). La bandeja compacta y las dos U dejan el lote en 354,63 g y 25,33 h. Dos bolsas de +5 °C y sus enlaces llevan el presupuesto a USD 146,59 prorrateados sin USB-C y la masa estimada a 4,33 kg. El puente único a 5 g queda en FS 2,92, inferior al mínimo de 3.

Con agua a 6 °C, ambiente a 30 °C y tapa cerrada, primer intervalo en 2–8 °C sin corriente de 6 min 48 s en la base, 10 min 50 s con gel a −18 °C aislado y 10 min 46 s con PCM. Preferir PCM por el riesgo de frío local del gel. Reponer el corte con el TEC a 5–7 °C requiere unas 6,9 h y recargar desde fusión completa unas 174 h bajo los supuestos del modelo. No hay ensayos físicos.
