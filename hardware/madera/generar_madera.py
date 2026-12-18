"""Contornos a tamaño real. Coordenadas locales desde abajo a la izquierda."""
import csv
from pathlib import Path
import ezdxf

DIR = Path(__file__).resolve().parent.parent
# Aberturas rectangulares x,y,L,H. Taladros x,y,D.
ojal = [(x,z,4.5) for x in (65,185) for z in (56,134)]
escape = (230,49,40,100)
paneles = [
    ('Piso y tapa',2,298,198,[]),
    ('Frente',1,298,190,[escape,(226,10,44,28),*ojal]),
    ('Trasera',1,298,190,[escape]),
    ('Izquierda',1,180,190,[]),
    ('Derecha',1,180,190,[(40,45,100,100)]),
    ('Marco térmico',1,180,190,[(58,73,64,44)]),
    ('Puente cinturón',2,56,102,[(28,12,4.5),(28,90,4.5)]),
    ('Calce puente',4,56,24,[(28,12,4.5)]),
    ('Refuerzo interior',2,56,102,[(28,12,4.5),(28,90,4.5)]),
    ('Listón piso',2,180,18,[]),
    ('Respaldo bisagra',2,60,25,[]),
    ('Respaldo cierre',1,48,24,[]),
]


grande = [
    ('Piso y tapa',2,338,292,[]),
    ('Frente',1,338,210,[(270,55,40,100),(266,10,44,28),
                          *((x,z,4.5) for x in (63,202) for z in (66,144))]),
    ('Trasera',1,338,210,[(270,55,40,100)]),
    ('Izquierda',1,274,210,[]),
    ('Derecha',1,274,210,[(87,55,100,100)]),
    ('Marco térmico',1,274,210,[(105,83,64,44)]),
    ('Puente cinturón',2,106,102,[(53,12,4.5),(53,90,4.5)]),
    ('Calce puente',4,106,24,[(53,12,4.5)]),
    ('Refuerzo interior',2,106,102,[(53,12,4.5),(53,90,4.5)]),
    ('Listón piso',2,274,18,[]),
    *paneles[10:]
]


def generar(paneles, archivo_base, espesor=9):
    with (DIR/(archivo_base+'.csv')).open('w') as archivo:
        w = csv.writer(archivo,lineterminator='\n')
        w.writerow('capa nombre cantidad largo_mm ancho_mm espesor_mm mecanizado_mm'.split())
        for i,(nombre,n,l,h,huecos) in enumerate(paneles,1):
            capa = f'P{i:02}'
            w.writerow([capa,nombre,n,l,h,espesor,str(huecos)])
    exportar_dxf(paneles, DIR/(archivo_base+'.dxf'))


def exportar_dxf(paneles, ruta, espacio_x=20):
    d = ezdxf.new('R2010',units=4)
    espacio = d.modelspace()
    y = 0
    for i,(_,n,l,h,huecos) in enumerate(paneles,1):
        capa = f'P{i:02}'
        d.layers.add(capa,color=1+i%6)
        estilo = {'layer':capa}
        for j in range(n):
            x = j*(l+espacio_x)
            for a,b,c,*alto in [(0,0,l,h),*huecos]:
                if not alto:
                    espacio.add_circle((x+a,y+b),c/2,dxfattribs=estilo)
                    continue
                puntos = [(x+a+u,y+b+v) for u,v in [(0,0),(c,0),(c,alto[0]),(0,alto[0])]]
                for p,q in zip(puntos,puntos[1:]+puntos[:1]):
                    espacio.add_line(p,q,dxfattribs=estilo)
        y += h+30
    d.saveas(ruta)


if __name__=='__main__':
    generar(paneles,'cortes')
    generar(grande,'cortes_grande')
