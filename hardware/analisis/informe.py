"""Compone el informe firmado a partir de los mismos resultados que los mapas."""
import csv
from pathlib import Path
from reportlab.pdfgen.canvas import Canvas
from reportlab import rl_config
rl_config.useA85 = 0
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont

D = Path(__file__).resolve().parent
DOC = D.parents[1]/'docs'
out = DOC/'informe_verificacion_esfuerzos'
for nombre,archivo in [('R','DejaVuSans'),('B','DejaVuSans-Bold')]:
    pm.registerFont(TTFont(nombre,'/usr/share/fonts/truetype/dejavu/'+archivo+'.ttf'))
pdf = Canvas(str(out)+'.pdf',pagesize=(596,842),invariant=True)
pdf.setTitle('V4 · Verificación mecánica')
pdf.setAuthor('Luis Viera')
md = []


def texto(x,y,s,t=10,fuente='R'):
    pdf.setFont(fuente,t)
    pdf.drawString(x,y,s)


def pagina(n,t):
    global y
    if n>1:
        pdf.showPage()
    texto(42,798,'V4    /    VERIFICACIÓN MECÁNICA                                  13 DIC 2026',10,'B')
    texto(42,750,t,21,'B')
    pdf.line(42,727,554,727)
    pdf.line(42,58,554,58)
    texto(42,36,'Luis Viera    /    Enfriador Peltier abierto',10,'B')
    texto(511,36,f'{n} / 9')
    md.append(('' if n>1 else '# V4 · Informe de verificación de esfuerzos\n\n')+'## '+t+'\n')
    y = 698


def bloque(t,s):
    global y
    md.append('### '+t+'\n\n'+s+'\n')
    texto(42,y,t,13,'B')
    y -= 23
    linea = ''
    for palabra in s.replace('`','').split():
        if pm.stringWidth(linea+palabra,'R',10)>510:
            texto(42,y,linea)
            linea = ''
            y -= 15
        linea += palabra+' '
    texto(42,y,linea)
    y -= 26
    assert y>48, (t,y)


def mapa(nombre,h):
    global y
    ruta = 'img/esfuerzos/'+nombre+'.png'
    md.append(f'![{nombre}]({ruta})\n')
    pdf.drawImage(str(DOC/ruta),42,y-h,512,h,preserveAspectRatio=True)
    y -= h+26


pagina(1,'Dos versiones de madera')
bloque('Exterior y cámara en mm · ancho × fondo × alto',
       'Pequeña 298 × 198 × 208, interior 140 × 100 × 110 antes de PE. Grande 338 × 292 × 228, interior 176 × 134 × 130 y luz teórica con PE de 175,6 × 133,6 × 129,6, sin rack y con dos alojamientos independientes. Reservar 304 × 222 × 238 y 344 × 316 × 258 respectivamente, más ventilación.')
bloque('Solo banco supervisado','Pequeña 3,969 kg y grande 6,057 kg. Ambas cumplen el cálculo estático con giro libre. Fallan con una bisagra bloqueada y en caída de 0,8 m. No autorizar transporte, izado sobre personas ni uso sanitario. No hay pesaje, certificados del lote ni ensayos de conjunto.')
bloque('Pequeña · inventario en gramos','Contrachapado 2049,85 según áreas netas del DXF con 650 kg/m³. XPS 191,5 por diferencia de prismas a 32 kg/m³ sin descontar rebajes. Impresos 367,81 por volumen STL. Reservas estimadas de 480 para kit y ventiladores, 200 para control y cableado, 250 para herrajes y eslinga, 110 para PE y acabados y 320 para ocho viales con 220 mL de agua. Sin fuente externa, batería ni cable del auto. Peso de cálculo 38,94 N. Pesar antes de repetir el análisis.')
bloque('Resistencia y rigidez','Manual de contrachapado, tabla 3-3, Combi de 9 mm y siete chapas. Dirección débil de flexión de 32,1 MPa y módulo de 6105 MPa. Se adoptan 16 y 4500 MPa por incertidumbre y humedad. El triplex C local carece de equivalencia demostrada. Exigir probetas en ambas direcciones y después de ciclos húmedos. La densidad es una hipótesis.')
bloque('Uniones y metales','Supuestos mínimos en MPa que se deben verificar en el lote. Apoyo lateral de la madera 8, presión bajo arandela 4, adhesivo en corte 0,5. Acero inoxidable y tornillos con fluencia de 180 y corte de 100. El precio de la bisagra genérica no acredita dimensiones ni resistencia. El asa trabaja por eslinga continua, el TPU solo protege la mano.')
bloque('Criterios','FS igual a capacidad dividida por demanda. Mínimo 3 en asa y cinturón y 2,5 en los demás casos. Combinaciones independientes. La masa final se usa también en la primera iteración para comparar geometrías bajo la misma carga. No se modelan choque vial, fatiga, fluencia térmica ni cargas sobre los viales.')
bloque('Fuentes de referencia','`https://koskisen.fi/wp-content/uploads/materials/HandBook-of-Koskisen-Plywood-2.pdf` y ficha de TPU 95A `https://polymaker.com/wp-content/tech-docs/PolyFlex_TPU95_PIS_EN_V1.1.pdf`. El filamento presupuestado requiere su propia caracterización.')
pagina(2,'Pequeña · factores de seguridad')
def tabla(archivo):
    global y
    filas = list(csv.reader((D/archivo).open()))
    for i,r in enumerate(filas):
        md.append('| '+' | '.join(r)+' |')
        if i==0:
            md.append('|---|---:|---:|---:|---|')
        for x,s in zip([42,272,345,418,490],r):
            texto(x,y,s,10,'B' if not i or s=='FALLA' else 'R')
        y -= 18
    md.append('')
    y -= 10

tabla('resultados.csv')
bloque('Lectura de la tabla','FS1 representa el dimensionamiento inicial y FS2 el reforzado. G indica el módulo de corte del TPU en MPa. Los estados son condicionales. Con los 5 g sobre un solo puente el FS final baja de 6,37 a 3,19. No confiar en reparto uniforme sin verificarlo en un útil instrumentado.')
bloque('Trazabilidad','Ejecutar `python3 -B hardware/analisis/verificar.py` y después `python3 -B hardware/analisis/informe.py`. Las cargas, resistencias y unidades están en el código. Los resultados sin redondeo de presentación se calculan antes de clasificar cada caso.')
pagina(3,'Pequeña · flexión y conexiones')
mapa('flexion',255)
bloque('Elementos finitos de viga','32 elementos cúbicos por tramo con apoyos simples y carga central. Se contrasta el momento máximo con FL/4 y se recupera la tensión lineal en el espesor de 9 mm. Luces de 180 mm en piso y 78 en puentes. Anchos efectivos iniciales de 120, 99 y 28 mm que pasan a 240, 198 y 56. Flechas finales de 0,216 mm en vertical, 0,175 en izado y 0,063 en frenado. El mapa usa coordenadas locales y no resuelve los orificios.')
bloque('Refuerzos y apriete','Dos listones encolados de 180 × 18 frente a una línea de 180 × 9. Eslinga de 150 a 500 N para dos veces el peso. En frenado se pasa de uno a dos M4 por puente activos y de 9 a 18 mm de apoyo con respaldo. Área roscada 8,78 mm². Precarga nominal por perno de 300 a 150 N, arandela de 10 a 22 mm con paso de 4,5. Se suma la reacción al apriete. Verificar extracción y punzonamiento con prueba física.')
bloque('Tapa y bloqueo','50 N a 198 mm en una franja que pasa de 60 a 180 mm. Tope a brazo efectivo de 160 mm con capacidad de 100 a 500 N. Pasador de 3 mm, hoja útil de 45 mm y espesor de 1 a 1,5 mm. En tope se suma la reacción a los 50 N con vuelo de 8 mm en una sola hoja. En bloqueo actúan 9900 N mm sobre una bisagra y un par de apoyo a 12 mm. Solicitar conjunto ensayado a 24,75 N m o eliminar el giro mediante tapa desmontable. Recalcular masa y costo.')
pagina(4,'Pequeña · impacto y validación')
mapa('impacto',224)
bloque('Compresión uniaxial Neo-Hookean','Sea e la compresión relativa y L = 1 − e. Con caras libres, U = A h G (L² + 2/L − 3) / 2000 en J para mm y MPa. Se resuelve U = peso × (0,8 + h e / 1000). G = E/3, con E de 33,6 MPa de referencia y sensibilidad al 60 %. FS = 0,20/e. La primera iteración utiliza la mitad del espesor final.')
bloque('Caída de 0,8 m','Demanda inicial de 31,15 J. Una pata de 40 × 40 × 20 mm almacena 15,05 J al 20 % con G reducido y requiere 5,56 mm de carrera. Cuatro patas simultáneas requieren 2,95 mm. Una esquina idealizada con toda la cara de 33 × 33 × 3 mm apenas almacena 1,54 J al 20 %. El contacto inicial puntual sería peor. La energía almacenada puede retornar como rebote.')
bloque('Decisión','Incluso con reparto perfecto entre patas falta margen. Para FS 2,5 se exige e menor o igual a 0,08. Con G reducido harían falta unos 456 cm³ efectivos por impacto antes de añadir masa. El TPU macizo por esquina penaliza el peso. Probar una cuna externa de espuma de absorción con curva dinámica conocida y recorrido largo. Medir aceleraciones, rebote, apertura y fugas con carga inerte en caras, aristas y esquinas antes de aprobar.')
pagina(5,'Pequeña · opción USB-C PD')
bloque('Alimentación y alcance','El trigger HUSB238 solicita 20 V y 3 A. Un fusible de 3 A CC precede al segundo XL4015, ajustado a 12,5 V para mantener margen sobre el rearme de 12,3 V. Dos diodos ideales Pololu 5398 aíslan esa salida y el jack protegido. El bus común alimenta el circuito base. El ESP32 mide el bus y desconoce el contrato y la reserva del banco.')
bloque('Conservación a 30 °C','Con 220 mL, un TEC a 3 A y control de 5 a 7 °C, trabaja 18 476 s de 22 675 s en 19 ciclos completos, un 81,48 %. El TEC consume 20,16 W medios. Con rendimiento de 90 % en su regulador, 3 W de ventilación y 2 W de control se obtienen 27,40 W en el bus. Se añaden 0,50 W equivalentes de pérdidas y se divide por 0,90 para el reductor PD. Resultan 31,00 W medios y 36,73 W de pico en el puerto.')
bloque('Arranque y selección','De 30 a 8 °C transcurren 58 min 41 s con 35,75 W medios y 34,97 Wh en el puerto. Hasta la primera pausa a 5 °C se consumen 48,66 Wh. El perfil de 12 V y 3 A no permite regular a 12,5 V. A 20 V, 45 W cubren el pico sin el margen del 25 %. Especificar 60 W o más con contrato de 20 V y 3 A por puerto. Medir irrupción y temperaturas.')
bloque('Tiempo en banda de 2 a 8 °C','Con celdas de 3,6 a 3,7 V y 85 % hasta el puerto, un banco de 20 000 mAh aporta 61,20 a 62,90 Wh. Se estiman 1,97 a 2,03 h con carga fría o 0,82 a 0,86 h en banda si parte de 30 °C. Con 27 000 mAh se obtienen 2,67 a 2,74 h o 1,51 a 1,57 h respectivamente. Cálculo por segundo en simulation/usb_c.py. Consultar docs/opcion_usb_c.md.')
bloque('Integración pendiente','Las cuatro partidas opcionales suman USD 21,34 sin cable ni banco. El paso de 14 × 6 mm afecta solo al PETG. Pesar placas, soportes y cableado antes de repetir los casos mecánicos. Los factores anteriores cubren la base. Verificar holguras, ventilación, pérdida de contrato y bloqueo inverso. Falta protección autónoma ante fallo del reductor. Sin validación física ni autorización de transporte.')
pagina(6,'Pequeña · autonomía pasiva')
bloque('Corte total a 30 °C','Tapa cerrada, 220 mL de agua inicialmente a 6 °C. Se mide el primer intervalo continuo hasta salir de 2–8 °C. Sin bolsas se calculan 6 min 48 s. Con dos geles de 85,05 g a −18 °C y tabiques de XPS de 4 mm se obtienen 10 min 50 s. Con dos bolsas de 100 g de PCM sólido a +5 °C se obtienen 10 min 46 s. Son medias calculadas, sin garantía para cada vial.')
bloque('Excursiones frías','Los tres casos nominales dan cero minutos bajo 2 °C. En una sensibilidad de contacto directo con gel a 4 W/K se sale a los 2 min 23 s y se acumulan 121 min bajo 2 °C, con mínima de 1,63 °C. La OMS indica acondicionar el hielo en portadores convencionales para vacunas sensibles. No extrapolar a gel comercial ni a este prototipo. Evitar el contacto de cualquier vial con metal o bolsas.')
bloque('Transferencia y cambio de fase','El modelo conserva UA y la conducción del TEC apagado. Se suponen 2 y 5 K/W con los ventiladores detenidos. Gel ULINE S-13376 aproximado por agua a 0 °C y 335 kJ/kg. Para savENRG OM05P se toman 213 kJ/kg en fusión y 271 en solidificación. Solo 2,59 de 42,6 kJ se aprovechan antes de alcanzar 8 °C. Datos, fichas e hipótesis en docs/autonomia_pasiva.md y cálculo en simulation/autonomia_pasiva.py.')
bloque('Recarga estimada con un TEC','Con enlace de aluminio de 0,32 W/K y control de 5 a 7 °C, reponer el corte nominal toma unas 6,9 h. Desde PCM líquido a 5 °C toma unas 174 h. Partiendo sólido, conserva al menos 97,6 % en 24 h simuladas. Con control de 3 a 4 °C la recarga total tarda 10,6 h con menor margen térmico. El gel requiere congelador externo. Medir gradientes y cortes por aire con agua.')
bloque('Geometría y masa opcional','Dos ranuras de 160 × 23 × 130 mm. Se pierden 0,462 L de 1,54 L brutos, un 30 %. Se mantienen ocho pasos Ø27. Con 200 g de PCM, 174 g de aluminio y 13,18 g menos de PETG se estiman 4,33 kg antes de ajustar envoltorios, espuma y adhesivo. En puente único a 5 g el FS baja a 3,19 × 3,969 / 4,33 = 2,92 frente a 3 requerido. No cumple. Energía de caída aproximada de 34 J. Los mapas anteriores corresponden a la base.')
bloque('Dictamen','Solo banco con agua. Preferir PCM de +5 °C. Reforzar y repetir ensayos.')
pagina(7,'Grande · factores de seguridad')
tabla('resultados_grande.csv')
bloque('Masa de cálculo con rack de 100 mm · 59,42 N','En gramos, tablero neto 3259,09 y XPS 356,69 sin descontar canales ni herrajes. Impresos 561,67. Kit 480, control 200, herrajes y eslinga 300, PE y acabados 160, treinta tubos con agua 520, dos PCM envasados 220. El rack corto reduce 69,38 g. Sin repuesto ni fuente externa.')
bloque('Caso más ajustado en servicio','Tapa a 50 N con FS 2,66. La condición de atasco y todas las caídas quedan fuera de especificación. FS1 y FS2 usan los criterios de las páginas 1 a 4.')
pagina(8,'Grande · flexión y uniones')
mapa('flexion_grande',250)
bloque('Método común de 32 elementos','Piso de luz 274 y ancho eficaz de 120 a 240 mm. Izado al doble del peso con ancho de 146 a 292 mm. Flechas finales de 1,164 y 0,638 mm. P10 de 274 × 18 en ambas aristas. Eslinga de 150 a 500 N. Validar el reparto de carga del piso mediante ensayo.')
bloque('Cinturón y fijaciones','Puente de luz 78 y ancho de 53 a 106 mm. A 5 g con dos puentes la flecha es 0,051 mm. Si solo trabaja uno, el FS baja a 3,95. Dos M4 de 50 por puente sobre 18 de madera efectiva. Misma transición de apriete, apoyos y arandelas que en la pequeña. No se comprueba desgarro local ni retención en choque.')
bloque('Tapa, tope y atasco','Carga a 292 mm, ancho eficaz de 60 a 180. Tope a 230 mm con reacción de 63,48 N. Mismo pasador y hojas que en la pequeña. Al trabarse, el momento alcanza 14,6 N m sobre una hoja. Para FS 2,5 exigir 36,5 N m en el conjunto incluido el apoyo o estudiar una tapa desmontable y volver a calcular.')
pagina(9,'Grande · impacto y límites térmicos')
mapa('impacto_grande',208)
bloque('Caída de 0,8 m · 47,54 J','Mismo criterio Neo-Hookean y geometrías de la página 4. Con G de 6,72 MPa se exige compresión del 72,48 % en esquina, 33,38 % en pata y 17,97 % en cuatro apoyos. Aun el último supera el 8 % admisible con margen. Evaluar una cuna externa y repetir costo, masa y ensayos. No se predice rotura del contenido.')
bloque('Selección de banco · un TEC1-12706 a 3 A','Con 220 mL a 30 °C y huecos rellenos de XPS se calculan 88 min 12 s hasta 8 °C y equilibrio continuo de 4,56 °C. Con PCM sólido a +5 °C el ingreso se adelanta a 66 min 39 s. Con peor disipación sube a 8,70 °C y falla. No extrapolar a sol directo. El puerto PD demanda 35,20 W medios en conservación y 36,73 W de pico. Repetir pesaje si se añade PD.')
bloque('Reserva independiente','Al corte desde 6 °C se estiman 384 s sin bolsas y 440 s con dos PCM sólidos de +5 °C preparados fuera. Sin puente de aluminio. Ver simulation/grande.py y docs/costos_v4.md. Confirmar dimensiones, gradientes, fijación de racks y sellado con agua. No usar muestras ni medicamentos.')
bloque('Firma','Luis Viera')
out.with_suffix('.md').write_text('\n'.join(md)+'\n')
pdf.save()
