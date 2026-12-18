#!/usr/bin/env python3
"""Verifica los STL de hardware/3d_print/stl/ antes de imprimir.

Proyecto Enfriador Peltier abierto · Licencia MIT.

Comprueba por pieza: archivo no vacío, tamaño coherente con el número de
triángulos (STL binario), tamaño de archivo ≤ 8 MB, caja envolvente
≤ 210 × 210 × 210 mm, apoyo en z = 0, ausencia de términos vetados en los bytes
y, con trimesh, estanqueidad (watertight), orientación coherente de caras, un
solo cuerpo y volumen positivo. También avisa de STL sobrantes (que ya no
pertenecen al diseño) o faltantes respecto del catálogo de generar_piezas_3d.py.
Sale con código 1 si algo falla.

Uso: python3 hardware/3d_print/verificar_stl.py [archivos.stl ...]
"""
from __future__ import annotations

import importlib.util
import struct
import sys
from pathlib import Path

DIR = Path(__file__).resolve().parent
LIMITE = 210.0          # mm por eje
MAX_BYTES = 8_000_000   # 8 MB


def _generador():
    spec = importlib.util.spec_from_file_location("piezas", DIR / "generar_piezas_3d.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def leer_binario(ruta: Path):
    datos = ruta.read_bytes()
    if len(datos) < 84:
        raise ValueError("archivo demasiado corto")
    n = struct.unpack_from("<I", datos, 80)[0]
    if len(datos) != 84 + 50 * n:
        raise ValueError(f"tamaño {len(datos)} no coincide con {n} triángulos")
    import numpy as np
    reg = np.frombuffer(datos, dtype=[("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")], count=n, offset=84)
    v = reg["v"].reshape(-1, 3)
    return n, v.min(axis=0).tolist(), v.max(axis=0).tolist()


def verificar(rutas=None, imprimir=True):
    """Devuelve (fallos, filas) con una fila por STL verificado."""
    gen = _generador()
    esperadas = list(gen._catalogo())
    todas = rutas is None
    rutas = rutas or sorted((DIR / "stl").glob("*.stl"))
    import trimesh
    fallos = 0
    filas = []
    if todas:
        nombres = {r.stem for r in rutas}
        faltan = [e for e in esperadas if e not in nombres]
        sobran = sorted(nombres - set(esperadas))
        if faltan:
            print("FALTAN:", ", ".join(faltan))
            fallos += len(faltan)
        if sobran:
            print("SOBRAN (STL obsoletos):", ", ".join(sobran))
            fallos += len(sobran)
    if imprimir:
        print(f"{'pieza':22s} {'triáng.':>8s} {'X':>7s} {'Y':>7s} {'Z':>7s} {'MB':>5s}  estanca  vol cm³  estado")
    for r in rutas:
        problemas = []
        try:
            n, lo, hi = leer_binario(r)
        except Exception as e:  # noqa: BLE001
            print(f"{r.stem:22s} ERROR: {e}")
            fallos += 1
            continue
        ext = [hi[i] - lo[i] for i in range(3)]
        mb = r.stat().st_size / 1e6
        if n == 0:
            problemas.append("vacío")
        if max(ext) > LIMITE:
            problemas.append(f"excede {LIMITE:.0f} mm")
        if r.stat().st_size > MAX_BYTES:
            problemas.append("supera 8 MB")
        if abs(lo[2]) > 0.05:
            problemas.append("no apoya en z = 0")
        if not gen.limpio(r.read_bytes()):
            problemas.append("contiene un término vetado")
        m = trimesh.load(r, force="mesh")
        estanca = bool(m.is_watertight)
        if not estanca:
            problemas.append("no estanca")
        if not m.is_winding_consistent:
            problemas.append("caras incoherentes")
        if m.volume <= 0:
            problemas.append("volumen no positivo")
        if m.body_count != 1:
            problemas.append(f"{m.body_count} cuerpos")
        estado = "OK" if not problemas else "FALLA: " + "; ".join(problemas)
        fallos += bool(problemas)
        filas.append(dict(pieza=r.stem, triangulos=n, x=ext[0], y=ext[1], z=ext[2], mb=mb,
                          estanca=estanca, volumen_cm3=m.volume / 1000, estado=estado))
        if imprimir:
            print(f"{r.stem:22s} {n:8d} {ext[0]:7.1f} {ext[1]:7.1f} {ext[2]:7.1f} {mb:5.2f}  "
                  f"{'sí' if estanca else 'NO':>7s}  {m.volume / 1000:7.1f}  {estado}")
    if imprimir:
        print("RESULTADO:", "OK" if fallos == 0 else f"{fallos} problema(s)")
    return fallos, filas


def main(argv):
    fallos, _ = verificar([Path(a) for a in argv] or None)
    return 1 if fallos else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
