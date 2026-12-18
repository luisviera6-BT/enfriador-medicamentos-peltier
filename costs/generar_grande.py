"""Escala las compras compartidas. Dos racks y dos PCM incluidos en la base."""
import csv
from decimal import Decimal
from pathlib import Path

d = Path(__file__).parent
cantidades = {'Triplex':'0.22','XPS':'0.44','PE':'0.45','Cinta':'4','Barniz':'0.35',
              'PETG':'0.51','M4x40':'4','Eslinga':'1.25','Burlete':'1.5'}
(d/'bom_pequena.csv').write_bytes((d/'bom.csv').read_bytes())
with (d/'bom.csv').open() as f:
    cab,*rows = csv.reader(f)
pcm = next(r for r in rows if r[1].startswith('savENRG'))
pcm[0] = 'Caja'
total = suma = Decimal(0)
with (d/'bom_grande.csv').open('w') as f:
    w = csv.writer(f,lineterminator='\n')
    w.writerow(cab)
    for r in rows:
        if r[0]=='Caja' and not r[2]:
            for extra in [pcm,['Caja','M4x50 para puentes','4','0.35','1.40',pcm[5],'','provisión','']]:
                suma += Decimal(extra[4])
                w.writerow(extra)
        if r[2]:
            if r[0]=='Caja':
                r[2] = cantidades.get(r[1].split()[0],r[2])
            r[4] = str(Decimal(r[2])*Decimal(r[3]))
            suma += Decimal(r[4])
        else:
            r[4] = str(suma)
            total += suma
            if r[0]=='Caja':
                r[-1] = str(total)
            suma = Decimal(0)
        w.writerow(r)
        if r[1]=='SUBTOTAL_USB_C':
            break
