"""Sólidos v4 en mm."""
import csv
import re
from pathlib import Path
from math import sqrt
from manifold3d import Manifold as M, OpType
import trimesh

DIR = Path(__file__).resolve().parent
_INVERTIDOS = ['samaL', 'nillatS', 'serolF', 'namdoR', 'arraP', 'nablA', 'otisiuL', 'ohcuL', 'niwdE',
               'allaM', 'zeravlA', 'oinotnA siuL', 'NPE', 'acincétiloP', 'acincetiloP', 'EARHSA', 'potpal',
               'arodatupmoc ed litátrop', '5,91', '5.91', 'V 91', '395', 'reitleP_sadneiT', 'esaberif',
               'devreser sthgir llA', 'elgoog.evird', 'osrucnoc', 'oetaM', 'MIF', '46esab', 'avaj.ramriF',
               'erotsyek', 'kpa.', 'baa.', 'v91', 'rotuaoc', 'rotua-oc', 'evirD', 'onofélet', 'onofelet',
               'arieV', 'ariev6siul']
TERMINOS = re.compile(b"|".join(re.escape(t[::-1].encode("utf-8")) for t in _INVERTIDOS), re.I)


def limpio(datos: bytes) -> bool:
    """True si los bytes no contienen ningún término vetado (sin distinguir mayúsculas)."""
    return not any(t[::-1].encode().lower() in d for d in (datos.lower(),) for t in _INVERTIDOS)


def caja(x,y,z,a=0,b=0,c=0):
    return M.cube((x,y,z)).translate((a,b,c))


def hueco(x,y,d,n=32):
    return M.cylinder(40,d/2,-1,n).translate((x,y,-1))


def panal(w,h):
    p = caja(w,h,2)
    for j in range(-10,11):
        for k in range(-10,11):
            x,y = w/2+j*6.75,h/2+(k+.5*(j%2))*4.5*sqrt(3)
            if 6<x<w-6 and 6<y<h-6:
                p -= hueco(x,y,7.6,6)
    return p


def rack(altura):
    # Vasos abiertos arriba. Fondo continuo, sin puentes suspendidos.
    partes = [caja(148,124,2)]
    for x in range(14,135,24):
        for y in range(14,111,24):
            pared = M.cylinder(altura,8.5,-1,48)-M.cylinder(altura+1,7,-1,48)
            partes.append(pared.translate((x,y,1)))
    return M.batch_boolean(partes, OpType.Add)


def _catalogo():
    bandeja = caja(122,88,9)-caja(112,12,11,5,38,-1)
    for x in (16,46,76,106):
        for y in (22,66):
            bandeja -= hueco(x,y,27)
    # Variante con dos tabiques de XPS en canales longitudinales.
    compacta = caja(122,64,9)-caja(112,3,11,5,30.5,-1)
    for x in (16,46,76,106):
        for y in (16,48):
            compacta -= hueco(x,y,27)
    # Canal U de luz 5, alas de 4 y alma de 1 mm, embutido en el piso.
    guia = caja(138,9,5)-caja(140,5,5,-1,2,1)
    return {
        'panal_entrada': (1,'PETG',panal(100,100)),
        'panal_escape': (2,'PETG',panal(40,100)),
        'nicho_12v': (1,'PETG',caja(44,28,12)-caja(40,24,12,2,2,2)
                      -hueco(16,14,9)-hueco(32,14,5.2)),
        'bandeja_viales': (1,'PETG',bandeja),
        'puno_asa': (1,'TPU',caja(92,32,10)-caja(96,26,4,-2,3,3)),
        'junta_bloque_frio': (1,'TPU',caja(72,52,2)-caja(62,42,5,5,5,-1)),
        'esquinero': (8,'TPU',caja(36,36,36)-caja(36,36,36,3,3,3)),
        'pata': (4,'TPU',caja(40,40,20)),
        'bandeja_pasiva': (1,'PETG',compacta),
        'rack_grande_13x75': (1,'PETG',rack(49)),
        'rack_grande_13x100': (1,'PETG',rack(74)),
        'guia_tabique': (2,'PETG',guia),
        # Topes laterales deslizantes, con ventanas y cara lisa hacia la bolsa.
        'separador_gel': (4,'PETG',caja(80,20,2)-caja(66,10,4,7,5,-1)),
    }


if __name__=='__main__':
    destino = DIR/'stl'
    destino.mkdir(exist_ok=True)
    with (destino/'piezas.csv').open('w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('pieza cantidad material x_mm y_mm z_mm gramos_lote horas_lote'.split())
        for nombre,(n,mat,obj) in _catalogo().items():
            raw = obj.to_mesh()
            m = trimesh.Trimesh(raw.vert_properties[:,:3],raw.tri_verts)
            assert m.is_volume and m.body_count==1
            m.export(str(destino/(nombre+'.stl')))
            gramos = m.volume*n*(1.21 if mat=='TPU' else 1.27)/1000
            w.writerow([nombre,n,mat,*map(int,m.extents),round(gramos,2),round(gramos/14,2)])
