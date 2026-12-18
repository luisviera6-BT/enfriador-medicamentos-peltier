# Alimentación opcional por USB-C PD

## A · Grande

Usar la misma rama PD de 20 V y 3 A de B, con [nicho común](../hardware/planos/planos_grande_lam6.svg). La [BOM A](../costs/bom_grande.csv) pasa de USD 146,07 a 167,41 sin cable ni banco. A 30 °C con 220 mL sin bolsas y un TEC a 3 A, se calculan 31,18 W en bus y 35,20 W en puerto durante ciclos completos de conservación. Pico PD 36,73 W, sin irrupción. Se mantiene el mínimo de 60 W y las protecciones y pruebas descritas abajo.

| Banco | Horas ya en frío | Horas totales desde 30 °C | Horas en banda desde 30 °C |
|---|---:|---:|---:|
| 20 000 mAh | 1,74–1,79 | 1,70–1,75 | 0,23–0,28 |
| 27 000 mAh | 2,35–2,41 | 2,29–2,35 | 0,82–0,88 |

[Modelo A](../simulation/grande.py) con celdas de 3,6–3,7 V y rendimiento 85 %. Hasta 8 °C pasan 1,47 h. Preenfriar en fuente y medir la transición. El cálculo excluye recarga de PCM y cualquier fallo de disipación. Pesar de nuevo el montaje PD antes de verificar esfuerzos.

## B · Pequeña y requisitos comunes

**Elegir un power bank de 60 W o más que anuncie 20 V y al menos 3 A continuos en un solo puerto.** Usar cable C a C de 3 A o superior. Dejar libres los demás puertos. Preenfriar con la fuente externa y comprobar el modo tras cambiar de alimentación. La opción solo recibe energía. El banco queda fuera de la caja y del presupuesto.

## Cuánta potencia hace falta

Se simulan ocho horas en las condiciones nominales del vehículo, aire a 30 °C sin sol, caja cerrada, 220 mL de agua, un TEC1-12706 a 3 A y control entre 5 y 7 °C. Ejecutar `python3 -B simulation/usb_c.py` desde la raíz. El [cálculo](../simulation/usb_c.py) contrasta las temperaturas por minuto y la energía con [simular](../simulation/simulacion.py). El modelo de un nodo omite gradientes, límites por la sonda de aire y calor adicional del convertidor hacia la cámara.

| Tramo | TEC activo | TEC medio W | Bus medio W | Puerto medio W | Pico PD W |
|---|---:|---:|---:|---:|---:|
| Desde 30 hasta 8 °C, 58 min 41 s | 100 % | 24,01 | 31,68 | 35,75 | 36,48 |
| Desde 30 hasta primera pausa a 5 °C, 81 min 07 s | 100 % | 24,20 | 31,89 | 35,99 | 36,73 |
| Conservación, 19 ciclos completos | 81,48 % | 20,16 | 27,40 | 31,00 | 36,73 |

Las dos primeras filas parten del mismo instante. Para entrar en banda se gastan 30,98 Wh en el bus y 34,97 Wh en el puerto. Hasta la primera pausa son 43,12 y 48,66 Wh respectivamente. En conservación se cuentan 18 476 s activos de 22 675 s entre los segundos 5088 y 27 763. El TEC absorbe unos 24,74 W cuando trabaja. El ciclo representa intervalos de marcha y pausa, con corriente fija durante la marcha.

- Bus = potencia eléctrica del TEC dividida por 0,90 para el XL4015 base, más 3 W de ventiladores continuos y 2 W de ESP32 y auxiliares. En pausa quedan 5 W. El pico de 32,56 W equivale a 2,71 A a 12 V.
- Puerto PD = (bus + 0,50 W) / 0,90. Se reserva medio vatio equivalente a la salida para OR, negociación y cableado, pendiente de medición. El segundo XL4015 baja de 20 V a 12,5 V para el bus nominal de 12 V y su umbral de rearme. La demanda máxima modelada es 1,84 A a 20 V. Con 25 % de margen se piden 45,92 W. Faltan medir la irrupción, arranque de ventiladores, consumo real a 12,5 V y calentamiento sostenido.

## Perfiles de salida

Comprobar los perfiles fijos PDO del puerto concreto. Las potencias de la cabecera son máximos comerciales, sin garantía de que exista cada fila. El montaje se configura para solicitar 20 V y 3 A.

| Perfil ofrecido | Potencia disponible | Banco 45 W | Banco 60 W | Banco 100 W |
|---|---:|---|---|---|
| 9 V / 3 A | 27 W | No | No | No |
| 12 V / 1,5 A | 18 W | No | No | No |
| 12 V / 3 A | 36 W | No | No | No |
| 15 V / 3 A | 45 W | No con este ajuste | No con este ajuste | No con este ajuste |
| 20 V | 45 / 60 / 100 W | 2,25 A, condicionado | 3 A, sí | 5 A disponibles, sí a 3 A |

Muchos bancos omiten 12 V PD o limitan 12 V a 1,5 A. A veces esa cifra corresponde solo a USB-A, como en `https://www.anker.com/products/a1638-10k-45w-power-bank`. A 12 V / 3 A directos hay potencia teórica para 32,56 W, pero falta margen, el reductor no puede elevar a 12,5 V y una caída puede impedir el rearme a 12,3 V. No puentear el regulador. A 15 V / 3 A habría potencia nominal con otra configuración, sujeta a comprobar regulación y margen.

A 20 V / 2,25 A los 45 W cubren el pico simulado. Solo considerar ese banco con negociación compatible y ensayo de transitorios. Queda por debajo del margen elegido y no garantiza el contrato configurado. **El mínimo especificado para esta variante es 60 W a 20 V.** Un banco de 100 W puede negociar 3 A sin usar toda su potencia. La autonomía depende de los Wh.

## Horas estimadas en 2–8 °C

Energía nominal = mAh / 1000 × 3,6 a 3,7 V de celda. Al puerto llega un 85 % estimado. La conversión del reductor PD ya está en la columna de potencia del puerto. Usar los Wh impresos en el banco si se conocen.

| Capacidad | Wh nominales | Wh al puerto | Horas en banda si ya está fría | Horas totales desde 30 °C | Horas en banda desde 30 °C |
|---|---:|---:|---:|---:|---:|
| 20 000 mAh | 72–74 | 61,20–62,90 | 1,97–2,03 | 1,80–1,84 | 0,82–0,86 |
| 27 000 mAh | 97,2–99,9 | 82,62–84,92 | 2,67–2,74 | 2,48–2,55 | 1,51–1,57 |

En frío se dividen los Wh disponibles por la media de 31,00 W. La fase inicial del ciclo puede variar el resultado. Desde caliente se integra el consumo segundo a segundo hasta agotar el banco y se descuenta el tiempo hasta 8 °C para la última columna. Se excluye cualquier permanencia pasiva después del apagado. Los intervalos reflejan solo la tensión nominal de celda. Envejecimiento, temperatura, aperturas y apagado automático pueden acortarlos. Con disipación deficiente el equipo incluso puede no alcanzar 8 °C. Ensayar con agua y registro independiente antes de confiar en las cifras.

## Integración y referencias

Ver [esquema](../hardware/electrico.svg), [conexiones y pruebas](../hardware/conexiones.md), [detalle del nicho](../hardware/planos/planos_enfriador_3d_lam6.svg) y [presupuesto](costos_v4.md). Referencias de configuración y bloqueo inverso consultadas el 2026-12-13 en `https://learn.adafruit.com/adafruit-husb238-usb-type-c-power-delivery-breakout/pinouts` y `https://www.pololu.com/product/5398`. Prototipo de banco supervisado. La simulación en condiciones de vehículo no autoriza transporte ni uso médico.
