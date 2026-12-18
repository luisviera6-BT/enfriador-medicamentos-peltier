# Ecuador y Latinoamérica · v4 de madera

[BOM de ambas cajas](bom.csv) · [Cortes en mm](cortes.csv) · [Guía de armado](../../docs/guia-armado.md) · [Acumuladores](../../docs/autonomia_pasiva.md)

| Versión | Base USD | Límite USD | ¿Cumple? | Compra ampliada USD |
|---|---:|---:|---|---:|
| B pequeña | 119,40 | 120 | Solo prorrateada, por 0,60. No con compra completa | 183,81 |
| A grande | 146,07 | 165 | Solo prorrateada, por 18,93. No con compra completa | 391,82 |

Precios de referencia del 2026-12-13. Ecuador usa USD, factor 1. Para comparar mercados, el BCE del 2026-12-11 da 1 EUR = 1,0820 USD = 1,5524 CAD en `https://www.ecb.europa.eu/stats/exchange/eurofxref/shared/pdf/2026/12/20261211.pdf`. Las columnas de origen registran la moneda y el precio por unidad de cálculo.

Filtrar por versión. TOTAL suma las partidas anteriores del mismo modelo, con el tablero, filamentos y PCM prorrateados. La compra ampliada cuenta tablero y bobinas completos y en A la caja de 50 PCM. Faltan portes, trabajo, herramientas, batería y USB-C. Las provisiones remiten a las listas de [B](../../costs/bom_pequena.csv) y [A](../../costs/bom_grande.csv) y suman USD 16,05 y 19,95 respectivamente. No hay oferta cerrada. Ver [hipótesis de compra](../../docs/costos_v4.md).

B se cotiza sin gel. A lleva dos PCM a +5 °C importados por USD 8 imputados. La fila alternativa de Kywi se suma a B o reemplaza esos USD 8 en A. Así resultan USD 125,30 y 143,97 con dos Igloo, sujetos a prueba de espesor. Mantener las barreras. Uso exclusivo de banco con agua, sin transporte ni uso médico.

## Taller

Tablero sellado de 9 mm, formato de referencia 2440 × 1220. Usar [DXF B](../../hardware/cortes.dxf) o [DXF A](../../hardware/cortes_grande.dxf) con la lista de la misma versión. Coordenadas locales desde abajo a la izquierda. Cada terna da centro y diámetro, cada cuaterna origen, largo y alto. Aplicar compensación de herramienta en taller.

Unión a tope con cola y tornillos. No hay dientes en los archivos. Medir espesor real y recalcular si difiere de 9 según el [método imperial](../us-ca/README.md). Si se rediseña con dientes, hacerlos del largo del espesor real y probar el ajuste con un retal. Mantener 140 × 100 × 110 en B y 176 × 134 × 130 en A antes del forro. Fuente externa aislada de 12 V y 5 A, confirmar red y clavija locales según las [conexiones](../../hardware/conexiones.md).
