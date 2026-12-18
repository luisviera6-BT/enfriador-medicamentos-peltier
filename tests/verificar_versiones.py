"""Complemento de la auditoría histórica. Ejecutar con python3 -B desde la raíz."""
import csv
from ast import literal_eval
from decimal import Decimal
from pathlib import Path
import ezdxf
from ezdxf import bbox
import pymupdf
import trimesh

raiz = Path(__file__).resolve().parents[1]
hw = raiz/'hardware'
costos = raiz/'costs'
assert (costos/'bom.csv').read_bytes() == (costos/'bom_pequena.csv').read_bytes()


def cad(ruta):
    dibujo = ezdxf.readfile(ruta)
    auditoria = dibujo.audit()
    assert dibujo.units == 4 and not auditoria.errors and not auditoria.fixes
    return dibujo.modelspace()


def validar(version, sufijo, prefijo, total):
    suma = base = Decimal(0)
    with (costos/f'bom_{version}.csv').open() as f:
        for r in csv.DictReader(f):
            valor = Decimal(r['costo_total_usd'])
            if r['cantidad']:
                assert valor == Decimal(r['cantidad'])*Decimal(r['costo_unitario_usd'])
                suma += valor
            else:
                assert suma == valor
                if r['grupo'] in ('Frio','Control','Energia','Caja'):
                    base += suma
                if r['grupo']=='Caja':
                    assert base == Decimal(r['TOTAL_base_usd']) == Decimal(total)
                suma = Decimal(0)
    assert not suma and base == Decimal(total)
    espacio = cad(hw/f'cortes{sufijo}.dxf')
    with (hw/f'cortes{sufijo}.csv').open() as f:
        paneles = list(csv.DictReader(f))
    assert len(paneles)==12
    for r in paneles:
        capa = r['capa']
        grupo = espacio.query(f'*[layer=="{capa}"]')
        n,w,h = (int(r[k]) for k in ('cantidad','largo_mm','ancho_mm'))
        assert bbox.extents(grupo).size.isclose((n*w+20*(n-1),h,0))
        operaciones = literal_eval(r['mecanizado_mm'])
        assert len(grupo)==n*(4+sum(1 if len(op)==3 else 4 for op in operaciones))
        for x,y,d,*alto in operaciones:
            if alto:
                assert 0<=x<=w-d and 0<=y<=h-alto[0]
            else:
                assert d/2<=x<=w-d/2 and d/2<=y<=h-d/2
    planos = hw/'planos'
    cad(planos/(prefijo+'.dxf'))
    with pymupdf.open(planos/(prefijo+'.pdf')) as pdf:
        assert len(pdf)==7
        for k,page in enumerate(pdf,1):
            svg = planos/f'{prefijo}_lam{k}.svg'
            assert svg.stat().st_size<=5_000_000 and f'Lámina {k}/7' in svg.read_text()
            assert page.get_text().strip()
    with (hw/f'analisis/resultados{sufijo}.csv').open() as f:
        casos = list(csv.DictReader(f))
    assert len(casos)==24
    for c in casos:
        falla = c['caso'].startswith(('Atasco','Esquina','Pata','Cuatro'))
        assert (c['estado']=='FALLA')==falla==(float(c['FS2'])<float(c['objetivo']))
    print(version, base, 'USD, 12 capas, 7 láminas, 24 casos')


validar('pequena','','planos_enfriador_3d','119.3954')
validar('grande','_grande','planos_grande','146.0724')
for largo,alto in ((75,50),(100,75)):
    rack = trimesh.load(hw/f'3d_print/stl/rack_grande_13x{largo}.stl')
    assert tuple(rack.extents)==(148,124,alto)
    # El corte a media altura debe contener dos contornos por tubo.
    seccion = rack.section(plane_origin=[0,0,alto/2],plane_normal=[0,0,1])
    diametros = sorted(round(curva[:,0].max()-curva[:,0].min(),3) for curva in seccion.discrete)
    assert diametros==[14]*30+[17]*30
    assert largo+2 < 129.6
    print(largo,'mm, 30 vasos de paso interior 14')
