"""Comprobar con python3 -B tests/verificar_regiones.py desde la raíz."""
from ast import literal_eval
import csv
from decimal import Decimal as D
from pathlib import Path
import sys

import ezdxf
from ezdxf import bbox

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from simulation.mercado import resultados

FX = {'EUR': D(1), 'USD': D('1.0820'), 'CAD': D('1.5524')}
LIMIT = {'B': 120, 'A': 165}


def check_cost(folder, markets):
    sums = {}
    totals = {}
    options = set()
    with (folder/'bom.csv').open() as f:
        rows = csv.reader(f)
        next(rows)
        for size, market, group, _, qty, cc, unit, total, date, url, _, src, price in rows:
            key = market, size
            assert date == '2026-12-13' and cc == markets[market]
            if group == 'TOTAL':
                assert sums[key] == D(total) and key not in totals
                usd = D(total)*FX['USD']/FX[cc]
                assert (usd <= LIMIT[size]) == (market == 'EC')
                print(market, size, cc, total, 'USD', round(usd, 2))
                totals[key] = usd
                continue
            assert url.startswith('https://') or (folder/url).is_file()
            assert D(unit) == (D(price)*FX[cc]/FX[src]).quantize(D('.0001'))
            assert D(total) == D(unit)*D(qty)
            if group in ('Alternative', 'Alternativa'):
                assert key in totals
                options.add(key)
            else:
                assert key not in totals
                sums[key] = sums.get(key, D(0))+D(total)
    assert set(totals) == options == {(m, v) for m in markets for v in LIMIT}


def check_cuts(folder):
    imperial = folder.name == 'us-ca'
    stocks = ['3-8','11-32'] if imperial else ['9mm']
    with (folder/'cortes.csv').open() as f:
        rows = list(csv.reader(f))[1:]
    assert len(rows) == 24*len(stocks)
    for stock in stocks:
        for size in LIMIT:
            path = ROOT/'hardware'/('cortes.dxf' if size == 'B' else 'cortes_grande.dxf')
            if imperial:
                path = folder/f'{size}_{stock}.dxf'
            doc = ezdxf.readfile(path)
            audit = doc.audit()
            assert doc.units == 4 and not audit.errors and not audit.fixes
            panels = [r for r in rows if r[:2] == [size, stock]]
            assert [r[2] for r in panels] == [f'P{i:02}' for i in range(1,13)]
            for _, _, layer, _, qty, width, height, thickness, ops, *inch in panels:
                w,h,t = map(float,(width,height,thickness))
                n = int(qty)
                cuts = literal_eval(ops)
                if layer == 'P01':
                    assert abs(w-3*t-(271 if size=='B' else 311)) < 1e-6
                    assert abs(h-2*t-(180 if size=='B' else 274)) < 1e-6
                if imperial:
                    dims = [(w,h,t), *cuts]
                    converted = [tuple(map(float, inch[:3])), *literal_eval(inch[3])]
                    for a,b in zip(dims, converted, strict=True):
                        assert all(abs(x/25.4-y)<1e-6 for x,y in zip(a,b,strict=True))
                parts = doc.modelspace().query(f'*[layer=="{layer}"]')
                extent = bbox.extents(parts).size
                assert extent.isclose((n*w+(25 if imperial else 20)*(n-1),h,0))
                assert len(parts) == n*(4+sum(4 if len(c)==4 else 1 for c in cuts))
            print(path.name, 'OK')


for region, markets in [('latam', {'EC':'USD'}), ('us-ca', {'US':'USD','CA':'CAD'}), ('eu', {'EU':'EUR'})]:
    folder = ROOT/'regional'/region
    check_cost(folder, markets)
    check_cuts(folder)

for (name, _, b, a), times in zip(resultados(), [(821,656),(932,707),(788,625),(650,549),(646,440)], strict=True):
    assert (b[0],a[0]) == times and b[1] == a[1] == 0
    print(name, times)
