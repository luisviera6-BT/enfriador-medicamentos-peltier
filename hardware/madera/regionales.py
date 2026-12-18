"""Listas regionales y DXF de las dos variantes imperiales."""
import csv
from generar_madera import DIR, exportar_dxf, grande, paneles

ROOT = DIR.parent/'regional'
EN = ['Floor and lid', 'Front', 'Back', 'Left', 'Right', 'Thermal frame',
      'Belt bridge', 'Bridge spacer', 'Inner backing', 'Floor strip',
      'Hinge backing', 'Latch backing']


def adaptar(base, t, ingles=True):
    # Mantener los dos vanos libres de P06 y el fondo entre P02 y P03.
    delta = t-9
    for i, (nombre, n, w, h, ops) in enumerate(base, 1):
        if i <= 3:
            w = round(w+3*delta, 5)
        if i == 1:
            h = round(h+2*delta, 5)
        if i in (2, 3):
            ops = [(round(x+delta*(2 if len(rest)==2 else 1), 5), y, *rest)
                   for x, y, *rest in ops]
        yield EN[i-1] if ingles else nombre, n, w, h, ops


def pulgadas(mm):
    return round(mm/25.4, 6)


def exportar(region, espesores):
    ingles = region != 'latam'
    with (ROOT/region/'cortes.csv').open('w') as out:
        writer = csv.writer(out, lineterminator='\n')
        if ingles:
            header = 'size stock layer panel qty length_mm width_mm thickness_mm operations_mm'
        else:
            header = 'version tablero capa nombre cantidad largo_mm ancho_mm espesor_mm mecanizado_mm'
        if region == 'us-ca':
            header += ' length_in width_in thickness_in operations_in'
        writer.writerow(header.split())
        for stock, t in espesores:
            for code, base in [('B', paneles), ('A', grande)]:
                rows = list(adaptar(base, t, ingles))
                if region == 'us-ca':
                    exportar_dxf(rows, ROOT/region/f'{code}_{stock}.dxf', espacio_x=25)
                for i, (name, qty, w, h, ops) in enumerate(rows, 1):
                    data = [code, stock, f'P{i:02}', name, qty, w, h, t, ops]
                    if region == 'us-ca':
                        data.extend([pulgadas(w), pulgadas(h), pulgadas(t),
                                     [tuple(map(pulgadas, op)) for op in ops]])
                    writer.writerow(data)


if __name__ == '__main__':
    exportar('latam', [('9mm', 9)])
    exportar('eu', [('9mm', 9)])
    exportar('us-ca', [('3-8', 9.525), ('11-32', 8.73125)])
