# Autonomía pasiva con tapa cerrada

## Acumuladores de mercado · 2026-12-13

Para ensayar en Ecuador, pedir una muestra del Igloo antes de vaciar el XPS. Si se quiere conservar el canal original, el Maxfripolar tiene espesor congelado documentado. Para reducir el riesgo de enfriamiento bajo cero, priorizar el OM05P ya sólido y equilibrado a +5 °C. No encontré en Ecuador ni en los demás mercados latinoamericanos consultados una oferta de PCM de +4 a +5 °C con precio y medidas compatibles verificables. El OM05P es una alternativa de importación estadounidense. Ningún envase garantiza por sí solo la temperatura de cada recipiente.

### Compatibilidad y corte de energía

Dos unidades iguales, tapa cerrada, ambiente a 30 °C, 220 mL de agua a 6 °C. Tiempo **min:s** hasta salir de 2–8 °C por primera vez. A y B usan los mismos huecos, en B con bandeja reducida. Medidas en mm en orden largo × alto × espesor. Precios de referencia por lote, sin envío. Las páginas pueden variar por localidad o disponibilidad.

| Producto y mercado | Medidas y carga por unidad | Compra | Ajuste en ambas cajas | B pequeña | A grande |
|---|---|---:|---|---:|---:|
| Maxfripolar TL100GR100 · México | 130 × 110 × ≈20 congelado, 100 g | MXN 584,36 / 100 | Topes a 132 | 13:41 | 10:56 |
| Igloo bolsa GEL · Kywi Ecuador | 155 × 100 × 25 de empaque, 210 g brutos | USD 2,95 / 1 | Canal ampliado, sin topes | 15:32 | 11:47 |
| BigDean azul rígido HDPE · Alemania | 150 × 80 × 20, 200 mL | EUR 15,33 / 8 | Topes a 152 | 13:08 | 10:25 |
| ULINE S-13376 · México, EE. UU. y Canadá | 127 × 69,85 × 19,05, 85,05 g | MXN 740,08 con IVA, USD 26 o CAD 35 / 96 | Topes a 129 | 10:50 | 09:09 |
| savENRG OM05P-5X6-100V · EE. UU. | 155,6 × 127 × 3,81 declarados, 100 g | USD 200 / 50 | Sin topes, medir espesor real | 10:46 | 07:20 |
| Sin acumuladores | Rellenar huecos de A, B de serie | — | — | 06:48 | 06:24 |

- México, precio de Maxfripolar y ficha de medidas en la página 9 del catálogo, `https://maxfripolar.mx/producto/gel-frio-refrigerante/` y `https://maxfripolar.mx/wp-content/uploads/2025/04/1.-Maxfripolar-Jalisco_compressed.pdf`. ULINE México cotiza la caja antes de IVA a MXN 638 en `https://es.uline.mx/Product/Detail/S-13376/Insulated-Shippers-and-Supplies/Cold-Packs-3-oz`.
- Ecuador, ficha directa de `https://www.kywi.com.ec/gel-pack-de-hielo-reutilizable-para-nevera-cooler-igloo/p`. Confirmar tamaño del gel sólido sin envoltorio comercial. FarmaDiabetes ofrece GEL001 de 150 g a USD 0,48 en `https://farmadiabetes.com.ec/producto/gel-pack-150-gramos/`. Se excluye del cálculo por falta de cotas.
- Alemania, lote con IVA y posible pedido mínimo en `https://www.hygi.de/bigdean-kuehlakku-blau-15x8x2-cm-200-ml-8er-set-hdpe-kunststoff-pd-1050207070`. Canadá en `https://www.uline.ca/Product/Detail/S-13376/Insulated-Shippers-and-Supplies/Cold-Packs-3-oz`. Fichas estadounidenses y propiedades en la sección de compra más abajo.

Ejecutar `python3 -B simulation/mercado.py` para reproducir la tabla con el [cálculo por producto](../simulation/mercado.py). Para geles y placa a −18 °C se usa el modelo de agua de ULINE, incluso para la masa bruta de Igloo y 200 g equivalentes de BigDean. Son hipótesis optimistas sobre la masa activa. Conductancia del par en W/K igual a 0,07 por la razón de áreas frontales respecto de ULINE, limitada a 0,12. Para Igloo se descuentan 4 mm del XPS efectivo en cada pared. Se conservan el área de fuga del canal y los parámetros de cada caja. Se omiten calces, sellos y puentes locales. La media mínima simulada fue 6 °C en los cinco casos. La tabla permite comparar escenarios, sin acreditar minutos de conservación ni ausencia de congelación local.

### Ajuste antes de sellar

- Canal de 160 × 23 × 130 en cada lado, con luz teórica de 159,6 × 22,6 × 129,6 tras PE de 0,2 por cara. Fabricar cuatro [separadores PETG](../hardware/3d_print/stl/separador_gel.stl) para los formatos cortos. Poner dos verticales por canal con la cara de 80 × 20 hacia los extremos del envase. Centrar en altura, cubrir aristas y bloquear por fuera con retales de XPS. Para una separación libre S usar (159,6 − S − 4) / 2 de calce por extremo, descontando el protector. Para Maxfripolar son 11,8 mm. Ajustar también el apoyo inferior y el respaldo para llenar el espacio libre sin presionar.
- Solo si hace falta para Igloo, ampliar a 27 hacia la madera manteniendo el tabique de 4. En coordenadas de la [guía](guia-armado.md), Y pasa a 48–75 y 217–244 en A, 30–57 y 141–168 en B. Quedan 39 y 21 de pared exterior respectivamente antes de rebajar herrajes. Mantener X y Z. Esta variante sustituye solo las cotas Y de la lámina 07. No cambia madera ni cámara central. Descartar si interfiere con refuerzos o fijaciones.
- Medir ambas fases, tapón, soldaduras y abultamiento. Pasar una plantilla con al menos 1 mm adicional total por eje por la boca y hasta el fondo. Comprobar extracción vertical y cierre sin forzar. Para PCM de B descontar además la invasión de la placa y su protección. No doblar ni perforar bolsas. Ensayar solo con agua y volver a pesar antes de recalcular esfuerzos.

## A · Grande con alojamientos independientes

La [BOM](../costs/bom_grande.csv) ya incluye dos PCM de +5 °C por USD 8 prorrateados. Cada espacio de 160 × 23 × 130 queda fuera de la cámara de 176 × 134 × 130. Conservar los tabiques de 4 y el PE según [lámina 07](../hardware/planos/planos_grande_lam7.svg). Confirmar bolsa sólida y cierre. Para ULINE, descontar los PCM y sumar USD 26 por la caja completa de gel, hasta 164,07. Acondicionar externamente ambas alternativas. Esta caja carece del enlace de aluminio de B.

[Simulación A](../simulation/grande.py) a 30 °C con 220 mL equivalentes a 6 °C y corte total. Se mantienen las propiedades de B con enlace al bloque nulo, pared equivalente 40, UA 0,22254 W/K y capacidad de 1479,6 J/K. El área de los dos huecos se resta de la ruta directa al instalar bolsas. El caso de referencia con gel usa ULINE.

Con PCM se transfieren solo 464 J antes de 8 °C. El beneficio de 56 s depende del acoplamiento supuesto. El ULINE en contacto accidental a 4 W/K da una media mínima de 2,12 °C, sin margen ante gradientes locales. Evitar contacto, medir extremos y no autorizar transporte. No aplicar los tiempos de recarga de B a esta caja.

## B · Pequeña con reserva opcional

**Recomendación para el banco**. Probar dos savENRG de +5 °C con barrera continua y enlace térmico al bloque. El modelo gana unos cuatro minutos y permite reponer la reserva con el TEC. El gel exige congelador externo y añade riesgo de frío local. Ningún resultado habilita el uso médico ni el transporte.

### Sensibilidad al contacto y recarga de B

La tabla de mercado usa ocho recipientes en B. Para ULINE el proveedor indica hasta 72 h en congelador externo. El TEC regulado no lo congela. Para el PCM se estiman unas 6,9 h de recarga tras el corte nominal o 174 h desde fusión completa con control 5–7 °C. Estos dos ensayos adicionales con ULINE acumulan el tiempo bajo 2 °C hasta superar 8 °C y excluyen cualquier recuperación del primer intervalo.

| Configuración | En banda desde el corte | Bajo 2 °C | Mínima media | Recarga |
|---|---:|---:|---:|---|
| a · Referencia ideal a 0 °C aún sólida | 8 min 33 s | 0 min | 6 °C | Externa |
| a · Fallo supuesto de barrera, gel a −18 °C | 2 min 23 s | 121 min | 1,63 °C | Externa |

**Una media en banda no descarta un vial frío.** El fallo es una sensibilidad extrema a contacto directo de 4 W/K para el par. Los 121 min son una excursión bajo 2 °C, no tiempo confirmado de congelación. La OMS indica acondicionar los paquetes de hielo en portadores convencionales para vacunas sensibles a congelación. Esa pauta no valida un gel comercial ni esta caja. Una bolsa parcialmente fundida tendrá menos reserva que la referencia sólida a 0 °C. Evitar contacto directo con vacunas o insulina. La FDA advierte que no se use insulina congelada. Consultar el etiquetado específico.

- OMS, catálogo de inmunización, sección de acumuladores acondicionados, `https://extranet.who.int/prequal/sites/default/files/media_document/immunization_devices_catalogue_1.pdf`.
- FDA, conservación de insulina, `https://www.fda.gov/drugs/emergency-preparedness-drugs/information-regarding-insulin-storage-and-switching-between-products-emergency`.

### Geometría y compra · 2026-12-13

[Planta y canal](../hardware/planos/planos_enfriador_3d_lam7.svg) · [Armado](guia-armado.md) · [BOM](../costs/bom.csv). Los dos alojamientos de 160 × 23 × 130 mm usan parte del aislante y bajan 20 mm en el piso. Cada conjunto ocupa una franja de 15 mm hacia dentro incluida la separación. La cámara central pasa de 140 × 100 × 110 a 140 × 70 × 110 mm. Se pierden **0,462 L de 1,540 L (30 %)** y quedan 1,078 L antes del PE. Descontando PE, ventilador saliente, plástico de bandeja y alas interiores de las U se estiman 1,476 y 1,032 L libres sin viales, pérdida aproximada de **0,444 L (30,1 %)**. Pliegues, sellos y cables pendientes de medir.

Caben ocho viales de ensayo Ø26 × 95 mm en pasos Ø27 con centros X 68, 98, 128, 158 e Y 83 y 115. Los bordes de la bandeja de 122 × 64 quedan a 1 mm de las guías. El último vial termina en X 171 y el ventilador llega a X 186,2. Verificar tapas y volumen interno antes de dosificar 27,5 mL por vial.

- savENRG Cool Pack OM05P-5X6-100V, 100 g de PCM por bolsa. Ficha de envase de 5 × 6,125 × 0,15 pulgadas (127 × 155,6 × 3,81 mm) en `https://rgees.com/wp-content/uploads/2019/10/COOL-Pack-Data-Sheet.pdf`. El espesor publicado es inconsistente con la densidad sólida de 727 kg/m³. Incluso repartidos sobre toda la cara, 100 g requieren 6,96 mm medios. Reservar unos 12 mm útiles por bolsa con respaldo ajustable. Comprobar ambas fases y el abultamiento real antes de fabricar.
- Material OM05P, transición a 5 °C, fusión 213 kJ/kg y solidificación 271 kJ/kg en intervalos de ensayo distintos. Calores específicos sólido/líquido 3,86 y 5,95 kJ/(kg K). Ficha `https://pcmpacks.com/wp-content/uploads/2023/05/13_TDS-OM05P-P_Cool_Pack_Technical_Data_Sheet.pdf`. Inflamable. Rechazar fugas y evitar fuentes de ignición.
- Venta OM05P-5X6-100V-SE-50P, USD 200 por 50, USD 4 por unidad imputada. Confirmar disponibilidad en `https://savenrg-pcm-pouch.com/products/savenrg-cool-packs`. Sumar USD 17,19 de aluminio de `https://www.zoro.com/zoro-select-aluminum-sheet-12-l-6-w-ash6061063-6x12/i/G614561550/` y USD 2 provisionales de adhesivo térmico. Subtotal PCM USD 27,19, equipo USD 146,59 o USD 338,59 comprando la caja completa de bolsas y manteniendo el prorrateo de la base. Sin USB-C ni flete.
- Gel genérico de referencia ULINE S-13376, 3 oz (85,05 g), 127 × 69,85 × 19,05 mm, congelación a 0 °C. USD 26 por 96 (unos USD 0,54 por par). El subtotal alternativo carga la caja completa. `https://www.uline.com/Product/Detail/S-13376/Insulated-Shippers-and-Supplies/Cold-Packs-3-oz`. El proveedor no publica entalpía del gel. Se aproxima como agua con 335 kJ/kg según OMS, lámina 153 de `https://www.who.int/docs/default-source/coronaviruse/act-accelerator/covax/training-on-pfizer-vaccine-management.pdf`. Se supone toda la masa activa y calores específicos de 2,10 y 4,18 kJ/(kg K). Confirmar por calorimetría.

## Balance reproducible

Ejecutar `python3 -B simulation/autonomia_pasiva.py`. Se conservan UA de 0,14925 W/K, capacidad de carga de 1229,6 J/K y función `modulo` de [la base](../simulation/simulacion.py). El [modelo ampliado](../simulation/autonomia_pasiva.py) reparte la entrada por pared entre carga y dos bolsas iguales agrupadas. Resta del UA el área de ambas ranuras (0,0416 m²) con XPS de 40 mm y la asigna al acumulador con 25 mm para gel o 35 mm con respaldo para PCM. Es una aproximación unidimensional que no resuelve los extremos ni los calces.

La carga recibe calor de las paredes, intercambia con las bolsas por la barrera y con la cara fría por el aire. Las bolsas reciben el flujo opuesto de la barrera, su entrada exterior y el intercambio con el bloque. La cara fría se resuelve con la temperatura de ambos nodos ponderada por sus conductancias y su resistencia equivalente en paralelo. El programa comprueba conservación de potencia a cada paso. Sin energía se anulan corriente y ventiladores, pero el TEC sigue conduciendo. Se suponen resistencias caliente/fría de 2 y 5 K/W por convección natural. Con los valores forzados del repositorio (0,38 y 1,3 K/W) aun sin corriente, los tiempos 0/a/b bajan a 4 min 06 s, 5 min 23 s y 5 min 36 s. Si se corta a 5 o 7 °C el PCM da 15 min 25 s o 5 min 39 s.

El XPS de 4 mm limita la conducción a través de 0,028 m² a unos 0,23 W/K antes de añadir aire y envoltorios. Se suponen 0,12 W/K efectivos para PCM y 0,07 para gel de menor área. Para el enlace metálico se adoptan 0,32 W/K incluyendo interfaces. Dos placas ideales de 60 × 3,2 mm con recorrido de 100 mm darían 0,64 W/K con aluminio de 167 W/(m K), densidad 2,70 g/cm³ según `https://www.epocrafter.com/wp-content/uploads/2026/06/EPOC_CRAFTER-Aluminum-6061-T6-SheetMetalFabrication-DataSheet.pdf`. Medir los tres acoplamientos. Se omite la inercia adicional del aluminio y el intercambio no uniforme dentro de la bolsa.

La entalpía parte de cero para sólido en transición. Por debajo o encima de la meseta se aplica calor sensible. En el corte se usan 42,6 kJ latentes para PCM y 57,0 kJ para gel. Al llegar a 8 °C el PCM solo absorbió 2,59 kJ (6,1 %) y el gel aún no empezó a fundirse. El cuello de botella es la transferencia de calor a través de la barrera y del bloque. Dividir toda la reserva por la fuga sobrestimaría la autonomía.

## Recarga y verificación

Con red se restauran las resistencias forzadas, 0,7 W internos y un TEC a 3 A por histéresis. Se parte de carga a 8 °C y PCM a 5 °C, líquido o fundido en la fracción anterior. Para dimensionar la recarga se asignan 54,2 kJ a solidificación completa según el ensayo inverso. Es una estimación separada, no un ciclo reversible con dos energías latentes distintas. La primera solidificación completa puede perderse parcialmente en la pausa siguiente.

- A 5–7 °C, partiendo sólido con la carga a 5 °C, la fracción sólida mínima calculada en 24 h es 97,6 %. La recarga completa es muy sensible al contacto. Con 0,16 W/K no termina en 200 h y con 0,40 W/K tarda 39,6 h.
- A 3–4 °C en modo ENFRIAR se estiman 10,6 h completas o 46 min 32 s tras el corte nominal, con mínima media cercana a 3 °C en la recarga completa. Ensayar únicamente con agua. Aire y carga se tratan como un solo nodo. La protección por aire puede interrumpir antes y el bloque puede estar bajo cero. No anular protecciones.
- Validar con registro independiente en los ocho recipientes, ambas bolsas, aire y bloque. Repetir al inicio y al final de cada ciclo y medir la fracción solidificada. Interrumpir si cualquier recipiente sale de banda. Sin esas pruebas no se garantiza recarga, ausencia de congelación local ni tiempo útil mínimo.

Al repetir con paso de 0,5 s las tres primeras salidas nominales cambian como máximo 0,5 s. La recarga completa a 5–7 °C cambia de 174,2 a 172,4 h y la parcial de 6,92 a 6,91 h. La incertidumbre en las conductancias domina esa diferencia. Las cifras de la tabla corresponden al paso de 1 s.
