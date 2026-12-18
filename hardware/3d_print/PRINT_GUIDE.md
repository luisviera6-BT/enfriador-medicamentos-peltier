# Impresión funcional v4

## A · Grande para tubos

Del [catálogo común](stl/piezas.csv) imprimir las siete referencias compartidas en las cantidades indicadas. Son los dos tipos de panal, nicho, puño, junta, esquineros y patas. Omitir ambas bandejas y las guías. Añadir una unidad de cada rack. Usar las condiciones de material de la sección B. [Plano de detalle](../planos/planos_grande_lam4.svg).

| Rack PETG | Alto / profundidad útil mm | Masa g | Equipo con ese rack g |
|---|---:|---:|---:|
| [13 × 75](stl/rack_grande_13x75.stl) | 50 / 48 | 179,81 | 492,29 |
| [13 × 100](stl/rack_grande_13x100.stl) | 75 / 73 | 249,19 | 561,67 |

Base plana de 148 × 124 × 2 contra la cama y 30 vasos abiertos hacia arriba, sin soportes. Ø14 interior, Ø17 exterior, paso 24, primer centro en (14, 14). Comprobar pared de 1,5 en el laminador. Ensayar primero un vaso con tubo inerte etiquetado, comprobar extracción y que el tapón no choque con el vecino ni con la tapa. Las paredes guían el tubo, sin retención positiva. Usar un rack a la vez. Total de taller con ambos, 20 piezas, PETG 456,03 g y TPU 285,45 g, 741,48 g en 52,96 h. El verificador examina los 13 modelos de ambas versiones.

## B · Pequeña para ampollas y envases de vacunas

Base de ocho modelos y 19 piezas. Hay tres modelos opcionales para la pequeña, incluidos los topes para gel. [Catálogo por lote](stl/piezas.csv) · [Dimensiones](DIMENSIONES.txt) · [Lámina](../planos/planos_enfriador_3d_lam4.svg).

Imprimir en mm como exportado, al 100 % de relleno, boquilla 0,4 mm y capa 0,20 mm. Usar cuatro perímetros donde quepan. PETG para los tres panales, nicho y bandeja. TPU 95A seco para ocho esquineros, cuatro patas, puño y junta. Ajustar temperatura con la ficha del lote y probar TPU a 20 mm/s. El puente interior del puño puede requerir apoyo soluble o girarlo sobre un extremo para dejar el conducto vertical. Evitar soportes en los canales de aire. Medir la holgura antes de imprimir el lote.

- Panales de 2 mm. Ajustar el perímetro a la ventana lijando por igual. Pegar a topes internos manteniendo el frente al ras. Revisar que no exista contacto con las aspas ni acceso a ellas.
- Nicho con fondo perforado para el conector y el LED. Presentar placa, cable y alivio de tracción antes de encolar. Verificar paso de 9 mm y LED de 5 mm.
- Bandeja perforada con ranura de circulación, sin fondo. Los envases se apoyan en el forro. Comprobar estabilidad y dejar espacio hasta el ventilador. Pasar la cinta por el puño antes de cerrar la costura.
- El TPU no sustituye a la eslinga ni acredita protección en caída. La junta queda alrededor del paso frío y nunca entre cerámica y metal.

El cálculo usa volumen neto por densidad de 1,27 g/cm³ para PETG y 1,21 para TPU. Total 367,81 g y 26,27 h a 14 g/h sin purgas ni soportes. Verificar tiempos y masa con el laminador. Ejecutar `python3 -B hardware/3d_print/verificar_stl.py` antes de imprimir.

### Nicho USB-C opcional

Usar el mismo STL base. Antes de montar, abrir solo en el fondo de PETG la ventana de 14 × 6 mm de la [lámina 06](../planos/planos_enfriador_3d_lam6.svg). Mirando el frente, iniciar en X 23 e Y 19 desde la esquina inferior izquierda. Desbarbar, presentar la placa horizontal detrás del LED y probar inserción completa con el cable elegido. Ajustar la sujeción trasera a la placa real sin forzar el conector. Conservar el hueco de madera.

### Variante con dos acumuladores

Sustituir `bandeja_viales` por una [bandeja pasiva](stl/bandeja_pasiva.stl) de 122 × 64 × 9 y dos [guías](stl/guia_tabique.stl) de 138 × 9 × 5 en PETG. Imprimir plano, canal hacia arriba, sin soportes. Desbarbar y comprobar con un retal que la abertura de 5 acepta XPS de 4 con PE de 0,2 por cara. Medir los ocho pasos Ø27 y la ranura de 3. No forzar el envase ni dejar aristas hacia las bolsas.

Son 42,15 g en lugar de 55,33 g. Conjunto alternativo de 21 piezas, 69,18 g de PETG y 285,45 g de TPU, unas 25,33 h. La [lámina 07](../planos/planos_enfriador_3d_lam7.svg) indica la posición. Seguir el [armado](../../docs/guia-armado.md) antes de cerrar el forro.

### Topes opcionales para gel · A y B

Imprimir cuatro [separadores](stl/separador_gel.stl) en PETG con la cara de 80 × 20 sobre la cama, altura 2 mm, capas de 0,2 y relleno completo. Sin soportes. Lote teórico de 9,55 g y 0,68 h adicional. Desbarbar incluso la ventana, cubrir con PE y seguir el [ajuste por formato](../../docs/autonomia_pasiva.md). Usar solo para bolsas o placas cortas.
