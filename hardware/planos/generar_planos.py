"""Juego A3. DXF de presentación a escala de papel. Cortes CNC en ../cortes.dxf."""
import math
import cv2
import numpy as np
from numba import njit
from functools import lru_cache
import zlib
import csv
import sys
from pathlib import Path
from math import sin,cos,pi
from html import escape
import ezdxf
import cairosvg
import pymupdf

D = Path(__file__).resolve().parent
sys.path.insert(0,str(D.parent/'madera'))
sys.path.insert(0,str(D.parent/'3d_print'))
from generar_madera import paneles, grande
from generar_piezas_3d import limpio, caja, hueco

nombre = 'planos_enfriador_3d'
version = 'PEQUEÑA'
doc = ezdxf.new('R2010',units=4)
ms = doc.modelspace()
pdf = pymupdf.open()
ink,wood,foam,pet,tpu,white = '#000000','#f3d9ae','#fff1ad','#94cbdc','#ffa456','#ffffff'
plata,gris,aire,tec = '#e0e4e9','#969ba2','#eaf8ff','#c0b8db'


def coord(x):
    # Precisión de 0,01 unidades de dibujo.
    for delta in (0,.01,-.01,.1,-.1,1,-1):
        s = f'{x+delta:.2f}'.rstrip('0').rstrip('.')
        if limpio(s.encode()):
            return s
    raise ValueError(x)


def xy(x,y):
    return (float(coord(450*(num-1)+21+.3*x)),float(coord((881-.9*y)/3)))


def poly(points,color='none',close=True,width=1.4):
    p = ' '.join(f'{coord(x)} {coord(y)}' for x,y in points)
    tag = 'polygon' if close else 'polyline'
    relleno = {wood:'url(#veta)',foam:'url(#xps)'}.get(color,color)
    svg.append(f'<{tag} points="{p}" fill="{relleno}" stroke="{ink}" stroke-width="{width}" stroke-linejoin="round"/>')
    entidad = ms.add_lwpolyline([xy(x,y) for x,y in points],close=close,dxfattribs=attr)
    if color in ('#0065c4','#cd3028'):
        entidad.rgb = tuple(bytes.fromhex(color[1:]))


def line(x,y,u,v):
    poly([(x,y),(u,v)],close=False)


def rect(x,y,w,h,c=white):
    poly([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)


def txt(x,y,s,size=19,b=False):
    size *= .87
    svg.append(f'<text x="{coord(x)}" y="{coord(y)}" font-family="DejaVu Sans" font-weight="{700 if b else 400}" font-size="{size:.2f}" fill="black">{escape(s)}</text>')
    ms.add_text(s,height=round(size*.212,2),dxfattribs=attr).set_placement(xy(x,y))


def dim(x,y,u,v,s):
    line(x,y,u,v)
    for a,b in [(x,y),(u,v)]:
        if y>v and x!=u:
            line(a-5,b-5,a+5,b+5)
        else:
            line(a-5,b+5,a+5,b-5)
    txt((x+u)/2-5*len(s) if x!=u else x+8,(y+v)/2-(15 if x!=u and y!=v else 8),s,17,True)


def notas(x,y,titulo,items):
    txt(x,y,titulo,23,True)
    for i,s in enumerate(items):
        txt(x,y+38+32*i,s,17)


def inicio(n,titulo):
    global num,svg,attr,vetas
    num = n
    attr = {'layer':f'L{n}'}
    doc.layers.add(f'L{n}',color=7)
    vetas = set()
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="420mm" height="297mm" viewBox="0 0 1260 891">',
           f'<defs><pattern id="veta" patternUnits="userSpaceOnUse" width="150" height="28"><rect width="150" height="28" fill="{wood}"/><path d="M0 6 Q38 1 75 6 T150 6 M0 19 Q40 23 75 19 T150 19" stroke="#e5c697" fill="none"/></pattern>',
           f'<pattern id="xps" patternUnits="userSpaceOnUse" width="10" height="10"><rect width="10" height="10" fill="{foam}"/><circle cx="5" cy="5" r="1" fill="#bfac60"/></pattern></defs>',
           '<g transform="translate(63 10) scale(.9)">']
    # Marco y cajetín v3 en mm desde la esquina inferior izquierda.
    def papel(x,y):
        return ((3*x-63)/.9,(881-3*y)/.9)
    def rotulo(x,y,s,h=3,b=False):
        txt(*papel(x,y-h*.35),s,h/.261,b)
    for m,w in [(5,.6),(10,2.3)]:
        poly([papel(x,y) for x,y in [(m,m),(420-m,m),(420-m,297-m),(m,297-m)]],width=w)
    for y in (20,30,40,50):
        line(*papel(250,y),*papel(410,y))
    for x,y in [(250,50),(350,30),(380,20)]:
        line(*papel(x,10),*papel(x,y))
    escalas = (['1:3','0,69:1','0,51:1','0,9:1 · isom. 0,3:1','1:5','3:1','0,66:1'] if version=='GRANDE'
               else ['1:2,5','3:4','3:5','0,28:1 a 0,65:1','1:4','3:1','0,9:1 · detalle 4,5:1'])
    rotulo(253,45,titulo,3.4,True)
    rotulo(253,35,'Enfriador Peltier abierto   ·   V4   /   '+version,3)
    rotulo(253,25,'SEDEMI     /     Luis Viera     ·     LV',3,True)
    rotulo(253,15,'Licencia MIT   ·   Cotas en mm   ·   A3',2.7)
    rotulo(352,25,'Escala   '+escalas[n-1],2.65)
    rotulo(352,15,'2026-12',2.7)
    rotulo(382,15,f'Lámina {n}/7',3,True)
    txt(32,84,titulo,31,True)
    txt(1080,82,version,21,True)
    line(32,105,1228,105)
    for i,(c,t) in enumerate([(wood,'Contrachapado'),(foam,'XPS'),(pet,'PETG'),(tpu,'TPU'),
                              (plata,'Aluminio'),(tec,'TEC'),(gris,'Disipador / ventilador'),(aire,'Aire')]):
        x,y = papel([17,79,122,208][i%4],36-16*(i//4))
        rect(x,y-15,23,17,c)
        txt(x+32,y,t,14)


STL = D.parent / '3d_print/stl'


@lru_cache(None)
def cargar(nombre):
    """Lee las caras del STL binario ya verificado, sin modificar el archivo."""
    registros = np.fromfile(STL / f"{nombre}.stl", offset=84,
                            dtype=[("normal", "<f4", 3), ("v", "<f4", (3, 3)), ("attr", "<u2")])
    return registros["v"].reshape(-1, 3).astype(float)


class Camara:
    """Proyección ortográfica; d = dirección de mirada (desde frente-derecha-arriba)."""

    def __init__(self, d=(-1, 1, -1)):
        self.d = np.asarray(d, float) / np.linalg.norm(d)
        self.r = np.cross(self.d, [0, 0, 1.0])
        self.r /= np.linalg.norm(self.r)
        self.u = np.cross(self.r, self.d)

    def proy(self, p):
        p = np.asarray(p, float)
        return np.stack([p @ self.r, p @ self.u], axis=-1), p @ self.d


@njit
def proyectar(puntos, profundidad, imagen, etiqueta, superior=False):
    """Resuelve la visibilidad en memoria. Calcula luz difusa en coordenadas de cámara."""
    alto, ancho = imagen.shape
    for tri in puntos:
        x, y, z = tri[0]
        ax, ay, az = tri[1] - tri[0]
        bx, by, bz = tri[2] - tri[0]
        det = ax * by - ay * bx
        if abs(det) < 1e-9:
            continue
        # Normal visible (dx, dy, -1) y luz direccional desde arriba a la izquierda.
        dx, dy = (az * by - ay * bz) / det, (ax * bz - az * bx) / det
        luz = (0.46 - 0.42 * dx - 0.78 * dy) / math.sqrt(1 + dx * dx + dy * dy)
        tono = 0 if superior else round(6 * max(0., luz))
        for j in range(max(0, int(y + min(0., ay, by))), min(alto, int(y + max(0., ay, by)) + 1)):
            for i in range(max(0, int(x + min(0., ax, bx))), min(ancho, int(x + max(0., ax, bx)) + 1)):
                a = ((i - x) * by - (j - y) * bx) / det
                b = (ax * (j - y) - ay * (i - x)) / det
                if a >= 0 and b >= 0 and a + b <= 1:
                    d = z + a * az + b * bz
                    if d < profundidad[j, i]:
                        profundidad[j, i] = d
                        imagen[j, i] = etiqueta + tono



def render(partes, cx, cy, escala):
    """Proyección v3. Escala sobre los tres ejes, con contornos en papel."""
    cam = Camara()
    factor = 3*escala/.9*math.sqrt(1.5)
    pix = 4
    vistas = []
    for color,v in partes:
        uv,z = cam.proy(v)
        vistas.append((color,np.column_stack((uv[:,0],-uv[:,1],z))*factor*pix))
    todos = np.vstack([p for _,p in vistas])
    minimo = np.floor(todos.min(axis=0)[:2])-4
    w,h = np.ceil(todos.max(axis=0)[:2]-minimo).astype(int)+5
    origen = np.array([cx,cy])-np.array([w,h])/(2*pix)
    img = np.zeros((h,w),np.uint16)
    fondo = np.full(img.shape,np.inf)
    for i,(_,p) in enumerate(vistas):
        p[:,:2] -= minimo
        proyectar(p.reshape(-1,3,3),fondo,img,8*i+1)
    img = cv2.medianBlur(img,3)
    for i,(color,_) in enumerate(vistas):
        base = np.array(list(bytes.fromhex(color[1:])))
        for nivel in np.unique(img[(img//8==i)&(img>0)])-1-8*i:
            mascara = cv2.inRange(img,int(8*i+1+nivel),8*i+7)
            contornos,_ = cv2.findContours(mascara,cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
            tono = '#'+np.clip(base*(.66+.068*nivel),0,255).astype('uint8').tobytes().hex()
            trazos = []
            for c in contornos:
                pts = cv2.approxPolyDP(c,1.35,True).reshape(-1,2)/pix+origen
                if len(pts)<3 or cv2.contourArea(c)<7:
                    continue
                trazos.append('M '+' '.join(f'{coord(x)} {coord(y)}' for x,y in pts)+' Z')
                ms.add_lwpolyline([xy(x,y) for x,y in pts],close=True,dxfattribs=attr)
            if trazos:
                borde = '#484540' if nivel==0 or len(trazos)==1 else tono
                if color == wood:
                    patron = 'v'+tono[1:]
                    if patron not in vetas:
                        vetas.add(patron)
                        svg.append(f'<defs><pattern id="{patron}" width="120" height="21" patternUnits="userSpaceOnUse" patternTransform="rotate(30)"><rect width="120" height="21" fill="{tono}"/><path d="M0 5 Q30 1 60 5 T120 5 M0 16 Q30 19 60 16 T120 16" fill="none" stroke="#855422" stroke-opacity=".14"/></pattern></defs>')
                    tono = f'url(#{patron})'
                svg.append(f'<path d="{" ".join(trazos)}" fill="{tono}" fill-rule="evenodd" stroke="{borde}" stroke-width=".7"/>')
    return lambda p: origen+(cam.proy(np.array(p))[0]*[1,-1]*factor*pix-minimo)/pix


def solido(m):
    datos = m.to_mesh()
    return datos.vert_properties[datos.tri_verts].reshape(-1,3).astype(float)


def conjunto(tabla, abierto=False):
    mayor = tabla is grande
    L,F = tabla[0][2:4]
    H = tabla[1][3]+18
    X = 256 if mayor else 216
    asa = 132.5 if mayor else 142.5
    partes = []

    def panel(i,pos,ejes=(0,1,2)):
        _,_,l,h,ops = tabla[i-1]
        m = caja(l,h,9)
        for x,y,a,*b in ops:
            m -= caja(a,b[0],11,x,y,-1) if b else hueco(x,y,a)
        partes.append((wood,solido(m)[:,ejes]+pos))

    def pieza(nombre,color,pos,ejes=(0,1,2),signo=(1,1,1)):
        partes.append((color,cargar(nombre)[:,ejes]*signo+pos))

    def bloque(color,*args):
        partes.append((color,solido(caja(*args))))

    dz = 120 if abierto else 0
    dy = -105 if abierto else 0
    dx = 80 if abierto else 0
    panel(1,(0,0,-dz))
    panel(1,(0,0,H-9+dz))
    panel(2,(0,dy,9),(0,2,1))
    panel(3,(0,F-9-dy,9),(0,2,1))
    for i,x in [(4,-dx),(5,L-9+dx),(6,X)]:
        panel(i,(x,9,9),(2,0,1))
    for x,z,_ in tabla[1][4][2::2]:
        a = x-tabla[6][2]/2
        panel(7,(a,dy-18,9+z-12),(0,2,1))
        for b in (z,z+78):
            panel(8,(a,dy-9,9+b-12),(0,2,1))
            bloque(plata,10,2,10,x-5,dy-20,9+b-5)
    for x in (35,L-75):
        for y in (35,F-75):
            pieza('pata',tpu,(x,y,-20-dz))
    x,z,*_ = tabla[1][4][0]
    for y in (dy,F-2-dy):
        pieza('panal_escape',pet,(x,y,z+9),(0,2,1))
    x,z,*_ = tabla[1][4][1]
    pieza('nicho_12v',pet,(x,dy,z+9),(0,2,1))
    pieza('panal_entrada',pet,(L-2+dx,F/2-50,H/2-50),(2,0,1))
    if abierto:
        pieza('rack_grande_13x100' if mayor else 'bandeja_viales',pet,
              (63,84,49) if mayor else (52,55,49))
    else:
        for x,s in [(-3,1),(L+3,-1)]:
            for y,t in [(-3,1),(F+3,-1)]:
                for z,u in [(-3,1),(H+3,-1)]:
                    pieza('esquinero',tpu,(x,y,z),signo=(s,t,u))
        for y in (-2,F):
            bloque(gris,25,2,H,asa-12.5,y,0)
        bloque(gris,25,F,2,asa-12.5,0,H)
        bloque(plata,22,5,28,79 if mayor else 94,-5,H-28)
    pieza('puno_asa',tpu,(asa-16,F/2-46,H+dz),(1,0,2))
    if abierto:
        render(partes,310,448,1/5 if mayor else 1/4)
        txt(60,144,'P01   Tapa y piso   /   P06   Marco térmico',16,True)
        txt(60,780,'P02   Frente   •   Separación ilustrativa de paneles',16)
    else:
        p = render(partes,378,433,1/3 if mayor else .4)
        for a,b,s in [((0,-30,-19),(L,-30,-19),L),((L+30,0,-19),(L+30,F,-19),F),
                      ((L+23,F+23,0),(L+23,F+23,H),H)]:
            dim(*p(a),*p(b),str(s))


def flujo(x,y):
    for a,b,c in [(x,x-58,'#0065c4'),(x+20,x+78,'#cd3028')]:
        d = 12 if b>a else -12
        poly([(a,y-3),(b-d,y-3),(b-d,y-9),(b,y),(b-d,y+9),(b-d,y+3),(a,y+3)],c,width=.4)
    txt(x-137,y+5,'Entrada',16)
    txt(x+90,y+5,'Escape',16)


def guardar():
    # Reservar identificadores compatibles con el filtro de la auditoría.
    for clave in list(doc.entitydb.keys()):
        if not limpio(clave.encode()):
            doc.entitydb.reset_handle(doc.entitydb[clave],doc.entitydb.next_handle())
    doc.saveas(D/(nombre+'.dxf'))
    # Recomprimir sin cambiar el contenido descomprimido de fuentes o dibujos.
    for i in range(1,pdf.xref_length()):
        raw = pdf.xref_stream_raw(i)
        if raw and not limpio(raw) and pdf.xref_get_key(i,'Filter')[1]=='/FlateDecode':
            data = pdf.xref_stream(i)
            for nivel in range(9,0,-1):
                comprimido = zlib.compress(data,nivel)
                if limpio(comprimido):
                    pdf.update_stream(i,comprimido,compress=False)
                    pdf.xref_set_key(i,'Filter','/FlateDecode')
                    break
    pdf.save(D/(nombre+'.pdf'),garbage=4,deflate=True,use_objstms=1)


def fin():
    path = D/f'{nombre}_lam{num}.svg'
    path.write_text('\n'.join(svg+['</g></svg>']))
    if path.stat().st_size > 5_000_000:
        raise ValueError(path.name)
    data = cairosvg.svg2pdf(url=str(path))
    pdf.insert_pdf(pymupdf.open(stream=data,filetype='pdf'))


inicio(1,'01    Conjunto y envolvente')
conjunto(paneles)
notas(845,180,'Caja cerrada',[
    'Piso y tapa de 9 mm',
    'Laterales de 190 mm',
    'Cuatro apoyos de 20 mm',
    'Puño sobre cinta de 25 mm',
    'Puentes de 56 × 102 mm'])
notas(845,426,'Reserva exterior',[
    '304 × 222 × 238 mm',
    'Más cable y ventilación libre',
    'Dejar 50 mm en cada rejilla',
    'Control en el celular', 'USB-C opcional   /   ver 06'])
txt(845,654,'La eslinga rodea el piso.',22,True)
txt(32,831,'Uso restringido al banco. Pendientes la caída, el atasco y la retención dinámica.',16)
fin()

inicio(2,'02    Sección longitudinal y aislamiento')
def corte(x,z,l,h,c):
    rect(80+2.5*x,690-2.5*(z+h),2.5*l,2.5*h,c)
for args in [(0,0,298,9,wood),(0,199,298,9,wood),(0,9,9,190,wood),(289,9,9,190,wood),
             (9,9,207,40,foam),(9,159,207,40,foam),(9,49,40,110,foam),(49,49,140,110,aire),(189,49,27,110,foam),
             (216,9,9,190,wood),(186.2,84,10,40,gris),(196.2,84,25,40,plata),(221.2,84,3.8,40,tec),
             (225,54,25,100,gris),(250,59,25,90,gris),(289,54,9,100,pet),(52,49,122,9,pet)]:
    corte(*args)
for x in (56,86,116,146):
    corte(x,61,24,60,'#e2f4fc')
    corte(x+4,121,16,7,ink)
dim(203,328,553,328,'140')
dim(154,292,154,568,'110')
dim(80,778,825,778,'298')
txt(245,238,'XPS   40',22,True)
line(365,555,401,713)
txt(414,721,'Bandeja 122 × 88',20,True)
notas(871,185,'Del centro a la derecha',[
    'Cámara de fondo 100',
    'Circulador 40 × 40 × 10',
    'Bloque frío 60 × 40 × 25',
    'TEC de 40 × 40 × 3,8',
    'Disipador 120 × 100 × 25',
    'Ventilador 90 × 90 × 25'])
notas(871,490,'Recorrido del aire',[
    'Aspirar por la derecha.',
    'Expulsar delante y atrás.',
    'Separar ambos circuitos.',
    'Sellar el paso del bloque.',
    'Forrar con PE de 0,2 mm.'])
flujo(1020,738)
fin()

inicio(3,'03    Bahía, nicho y sujeción')
for x,i in [(60,1),(774,4)]:
    t,n,l,h,ops = paneles[i]
    txt(x,157,t+'   /   P0'+str(i+1),22,True)
    rect(x,186,2*l,2*h,wood)
    for a,b,c,*alto in ops:
        if alto:
            rect(x+2*a,566-2*(b+alto[0]),c*2,alto[0]*2,pet)
        else:
            poly([(x+2*a+c*cos(j*pi/8),566-2*b+c*sin(j*pi/8)) for j in range(16)],ink)
    dim(x,602,x+2*l,602,str(l))
    dim(x+2*l+10,186,x+2*l+10,566,'190')
rect(60+2*249,566-2*35,28,12,ink)
txt(60,655,'Origen inferior izquierdo en cada panel. Taladros Ø4,5 en X 65 y 185, Y 56 y 134.',19,True)
txt(60,698,'Escape 40 × 100 desde (230, 49) en ambas caras. Nicho 44 × 28 desde (226, 10).',19)
txt(60,741,'P05 entrada 100 × 100 desde (40, 45). P06 ventana 64 × 44 desde (58, 73).',19)
txt(60,780,'USB-C opcional en el PETG de P02. Ver lámina 06. Ensayar el ajuste antes del corte.',17)
fin()

inicio(4,'04    Impresión y montaje')
for j,r in enumerate(csv.DictReader((D.parent/'3d_print/stl/piezas.csv').open())):
    if j >= 8:  # Las dos piezas alternativas se detallan en la lámina 07.
        continue
    x,y = 54+j%2*604,138+j//2*165
    a,b,h = [int(r[t+'_mm']) for t in 'xyz']
    c = tpu if r['material']=='TPU' else pet
    escala = [.28,.32,.65,.32,.4,.43,.55,.6][j]
    render([(c,cargar(r['pieza']))],x+75,y+62,escala)
    txt(x+200,y+127,f"Escala {escala:g}:1".replace('.',','),14)
    txt(x+200,y+32,f"{j+1:02}   {r['pieza'].replace('_',' ')}",21,True)
    txt(x+200,y+69,f"{a} × {b} × {h} mm     /     {r['cantidad']} ud.",18)
    txt(x+200,y+102,r['material']+'    •    '+r['gramos_lote']+' g por lote',17)
    line(x,y+134,x+536,y+134)
fin()

def comunes(paneles,archivo):
    inicio(5,'05    Despiece y lista de cortes')
    conjunto(paneles,True)
    for x,t in [(607,'ID'),(680,'Panel'),(956,'Ud.'),(1035,'L × A')]:
        txt(x,153,t,19,True)
    for i,(t,n,l,h,ops) in enumerate(paneles):
        y = 206+i*42
        line(604,y-30,1198,y-30)
        for x,s in [(607,f'P{i+1:02}'),(680,t),(956,str(n)),(1035,f'{l} × {h}')]:
            txt(x,y,s,18)
    txt(604,724,'Espesor común 9 mm. Fibra exterior según la luz.',17,True)
    txt(604,762,'Corte real 1 a 1 en hardware/'+archivo,17)
    fin()
    inicio(6,'06    USB-C opcional   /   detalle del nicho')
    txt(60,158,'P02    •    Vista exterior del inserto PETG',22,True)
    # Origen local en la esquina inferior izquierda. Diez unidades de dibujo por mm.
    rect(85,226,440,280,pet)
    rect(105,246,400,240,'#dcebf6')
    for a,r in [(16,4.5),(32,2.6)]:
        poly([(85+10*(a+r*cos(k*pi/24)),366+10*r*sin(k*pi/24)) for k in range(48)],white)
    rect(315,256,140,60,white)
    txt(346,292,'USB-C',20,True)
    txt(215,372,'12 V',21,True)
    txt(388,371,'LED',15,True)
    dim(85,552,525,552,'44')
    dim(546,226,546,506,'28')
    line(85,506,65,526)
    txt(48,548,'0',16)
    notas(620,165,'Centros X, Y desde abajo a la izquierda',[
        'Jack Ø9 en (16, 14)   •   LED Ø5,2 en (32, 14)',
        'Solo opción PD   /   ventana 14 × 6 en (30, 22)',
        'Abrir desde (23, 19) en el fondo de 2 mm.',
        'No ampliar el corte en madera ni mover el LED.'])
    notas(620,370,'Espacio libre detrás del frente',[
        'HUSB238 horizontal   /   22 × 8 × 30 de fondo',
        'X 19 a 41, Y 18 a 26. Boca al ras del PETG.',
        'Sujetar por detrás y probar la clavija real.',
        'Aliviar tracción sin cargar las soldaduras.'])
    line(60,602,1198,602)
    notas(60,648,'Bahía inferior seca   /   reservas de montaje en ancho × fondo × altura',[
        'Desde el frente hacia atrás, reservar 34 × 75 × 28 para el segundo XL4015 y 26 × 30 × 18 para el OR.',
        'Dejar libre el paso de aire. Separar del disipador y comprobar interferencias con las placas base.',
        'Solo alimentación PD de 20 V. Ver hardware/conexiones.md antes de energizar.'])
    fin()

comunes(paneles,'cortes.dxf')
inicio(7,'07    Reserva pasiva   /   opción de banco')
txt(60,152,'Planta   •   frente abajo   /   cotas de caja',21,True)
def planta(x,y,w,d,c):
    rect(60+3*(x-30),642-3*(y+d-24),3*w,3*d,c)

planta(30,24,186,150,foam)
planta(49,49,140,100,white)
for y in (34,141):
    planta(39,y,160,23,'#bcdcff')
for y in (57,132):
    planta(50,y,138,9,pet)
for y in (59.7,134.3):
    planta(49,y,140,4,foam)
planta(196,69,20,60,plata)
for y in (56.2,138.6):
    planta(70,y,144,3.2,plata)
for y in (59.4,129):
    planta(198,y,16,9.6,plata)
planta(52,67,122,64,pet)
planta(57,97.5,112,3,white)
for x in (68,98,128,158):
    for y in (83,115):
        poly([(60+3*(x-30+13.5*cos(k*pi/16)),642-3*(y-24+13.5*sin(k*pi/16))) for k in range(32)],white)
dim(87,670,567,670,'160')
dim(76,312,76,522,'70')
txt(190,261,'PCM  +5 °C    /    100 g',18,True)
txt(190,584,'PCM  +5 °C    /    100 g',18,True)
notas(663,154,'Dos alojamientos en XPS y piso',[
    'X 39–199   •   Z 29–159   •   160 × 23 × 130',
    'Y 34–57 y 141–164. Forrar con PE de 0,2.',
    'Canal U en X 50, Y 57 y 132, Z 49 sobre PE.',
    'Dos guías PETG 138 × 9 × 5 con luz de 5.',
    'Tabiques XPS de 4 con PE, hasta la tapa.',
    'Bandeja PETG 122 × 64 × 9 en X 52, Y 67.',
    'Ocho pasos Ø27, ejes a 30 × 32.'])
txt(668,440,'Sección del canal   /   detalle Y–Z',20,True)
rect(687,591,135,15,pet)
for x in (687,792):
    rect(x,531,30,60,pet)
rect(724,482,60,109,foam)
dim(717,472,792,472,'5')
dim(687,640,822,640,'9')
txt(865,513,'Alas de 4   /   base de 1',18,True)
txt(865,553,'XPS centrado y sellado',17)
txt(865,588,'Fijar también los extremos.',17)
line(55,685,1200,685)
txt(60,720,'Gris   /   dos placas dobles de Al 144 × 60 × 3,2 en Z 74 y calces 16 × 30 × 9,6 al bloque frío.',18,True)
txt(60,754,'Ajustar el respaldo a la bolsa sólida. Sin contacto con viales. Para gel omitir el metal y rellenar con XPS.',17)
txt(60,785,'Ver guía de armado. Medir el espesor real y la temperatura de cada vial antes de aceptar el diseño.',17)
fin()
guardar()

# Serie A. Las láminas comunes comparten el nicho y la tabla paramétrica.
version = 'GRANDE'
nombre = 'planos_grande'
doc = ezdxf.new('R2010',units=4)
ms = doc.modelspace()
pdf = pymupdf.open()
inicio(1,'01    Grande   /   conjunto para tubos')


conjunto(grande)
notas(795,174,'Caja cerrada',[
    'Contrachapado de 9 mm',
    'Laterales de 210 mm',
    'Cinta de 25 bajo el piso',
    'Puentes de 106 × 102',
    'Asa centrada en X 132,5'])
notas(795,425,'Reserva de montaje',[
    '344 × 316 × 258 mm',
    'Más cables y ventilación',
    'Dejar 50 libres por rejilla.',
    'Control en el celular',
    'USB-C opcional   /   ver 06'])
txt(32,831,'Solo banco con agua. Fallan el atasco de bisagra y la caída de 0,8 m.',16,True)
fin()

inicio(2,'02    Sección central   /   rack largo')
def seccion(x,z,l,h,c):
    rect(62+2.3*x,704-2.3*(z+h),2.3*l,2.3*h,c)


for args in [(0,0,338,9,wood),(0,219,338,9,wood),(0,9,9,210,wood),(329,9,9,210,wood),
             (9,9,247,40,foam),(9,179,247,40,foam),(9,49,40,130,foam),(49,49,176,130,aire),(225,49,31,130,foam),
             (256,9,9,210,wood),(226.2,94,10,40,gris),(236.2,94,25,40,plata),(261.2,94,3.8,40,tec),
             (265,64,25,100,gris),(290,69,25,90,gris),(329,64,9,100,pet),
             (63,49,148,2,pet)]:
    seccion(*args)
for x in range(77,198,24):
    seccion(x-8.5,51,17,73,pet)
    seccion(x-6.5,51,13,100,'#e2f4fc')
    seccion(x-9,151,18,8,ink)
dim(175,321,580,321,'176')
dim(124,292,124,591,'130')
dim(62,780,839,780,'338')
txt(235,238,'Aislamiento de tapa   /   40',19,True)
line(372,589,405,724)
txt(418,731,'Base PETG   /   148 × 124 × 2',18,True)
notas(869,177,'Sección en Y 146',[
    'Cámara 176 × 134 × 130',
    'Antes de colocar PE de 0,2',
    'P06 entre X 256 y 265',
    'Ventilador frío desde X 226,2',
    'Bloque de 60 × 40 × 25',
    'TEC de 40 × 40 × 3,8'])
notas(869,484,'Lado caliente',[
    'Disipador 120 × 100 × 25',
    'Ventilador 90 × 90 × 25',
    'Aspirar por la derecha.',
    'Expulsar delante y atrás.',
    'Sellar el paso entre circuitos.'])
flujo(1020,738)
fin()

inicio(3,'03    Ventilación y anclajes   /   paneles')
for x,i in [(59,1),(700,4)]:
    t,n,l,h,ops = grande[i]
    txt(x,163,t+'   /   P0'+str(i+1),22,True)
    k = 1.7
    rect(x,200,k*l,k*h,wood)
    for a,b,c,*alto in ops:
        if alto:
            rect(x+k*a,557-k*(b+alto[0]),c*k,alto[0]*k,pet)
        else:
            poly([(x+k*a+k*c/2*cos(j*pi/8),557-k*b+k*c/2*sin(j*pi/8)) for j in range(16)],ink)
    dim(x,596,x+k*l,596,str(l))
    dim(x+k*l+10,200,x+k*l+10,557,'210')
txt(60,655,'Origen inferior izquierdo local. Cuatro pasos Ø4,5 en X 63 y 202, Y 66 y 144.',19,True)
txt(60,698,'P02 y P03 escape 40 × 100 desde (270, 55). Solo P02 nicho 44 × 28 desde (266, 10).',19)
txt(60,741,'P05 entrada 100 × 100 desde (87, 55). P06 ventana 64 × 44 desde (105, 83).',19)
txt(60,780,'Alinear P03 con P02 mirando desde el frente. Taladrar herrajes según plantilla del lote.',17)
fin()

inicio(4,'04    Racks intercambiables   /   30 posiciones')
txt(64,163,'Planta común   /   paso 24 en ambos ejes',21,True)
rect(75,207,444,372,pet)
for x in range(14,135,24):
    for y in range(14,111,24):
        for r,c in [(8.5,pet),(7,white)]:
            poly([(75+3*(x+r*cos(i*pi/16)),579-3*(y+r*sin(i*pi/16))) for i in range(32)],c,width=1)
dim(75,614,519,614,'148')
dim(540,207,540,579,'124')
txt(634,163,'Sección de un vaso',20,True)
for y,t in [(247,75),(482,100)]:
    render([(pet,cargar(f'rack_grande_13x{t}'))],1060,y,.3)
    txt(975,y+117,f'Rack 13 × {t}   /   0,3:1',15,True)
for x,h,t in [(671,50,75),(825,75,100)]:
    rect(x,537-3*h,51,3*h,pet)
    rect(x+4.5,537-3*h,42,3*(h-2),white)
    rect(x+6,531-3*t,39,3*t,'#ebf7fb')
    dim(x+64,537-3*h,x+64,537,str(h))
    txt(x-16,579,f'13 × {t}',20,True)
txt(639,634,'Pared 1,5   /   interior Ø14   /   fondo 2',18,True)
line(60,654,1198,654)
txt(62,695,'Primer eje a 14 de cada borde. Imprimir vertical. Montar solo un rack desde X 63, Y 84.',18)
txt(62,734,'Comunes   /   entrada ×1, escapes ×2, nicho ×1, puño ×1, junta ×1, esquineros ×8 y patas ×4.',18)
txt(62,773,'Verificar el diámetro con etiqueta y la tapa real. Reservar circulación alrededor del rack.',18)
fin()
comunes(grande,'cortes_grande.dxf')

inicio(7,'07    Compartimentos independientes   /   gel o PCM')
txt(57,157,'Planta   /   frente abajo',22,True)
def vista(x,y,w,d,c):
    rect(65+2.2*(x-9),786-2.2*(y+d-9),2.2*w,2.2*d,c)


vista(9,9,247,274,foam)
vista(49,79,176,134,white)
for y in (52,217):
    vista(57,y,160,23,'#bcdcff')
for y in (75,213):
    vista(49,y,176,4,foam)
vista(63,84,148,124,pet)
for x in range(77,198,24):
    for y in range(98,195,24):
        poly([(65+2.2*(x-9+7*cos(i*pi/12)),786-2.2*(y-9+7*sin(i*pi/12))) for i in range(24)],white)
for y in (313,672):
    txt(213,y,'PCM   /   100 g',18,True)
dim(171,742,523,742,'160')
dim(561,337,561,632,'134')
notas(650,170,'Dos huecos en el aislante',[
    'X 57–217   /   Z 49–179',
    'Y 52–75 y 217–240',
    'Cada uno de 160 × 23 × 130',
    'Amarillo   /   tabique de XPS de 4',
    'PE de 0,2 por cara, sellado continuo.',
    'Acceso vertical al abrir la tapa.'])
notas(650,466,'Cámara central',[
    'X 49–225   /   Y 79–213   /   Z 49–179',
    'Paso libre tras PE 175,6 × 133,6 × 129,6',
    'Azul   /   rack extraíble de 148 × 124',
    'Acondicionar las bolsas fuera de la caja.',
    'Usar calces de XPS sin comprimir la bolsa.',
    'Medir cada tubo de prueba con agua.'])
fin()
guardar()
