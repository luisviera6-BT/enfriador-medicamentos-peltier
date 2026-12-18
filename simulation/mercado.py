"""Dos acumuladores iguales. Primer intervalo continuo en banda, en segundos."""
from dataclasses import replace
if __package__:
    from . import autonomia_pasiva as base, grande
else:
    import autonomia_pasiva as base
    import grande


def opciones():
    # Modelo de agua. Escalar el contacto por cara nominal hasta el límite
    # supuesto para dos bolsas grandes. Espesor exterior efectivo en metros.
    for nombre, gramos, largo, alto in (
        ('Maxfripolar', 100, 130, 110),
        ('Igloo', 210, 155, 100),
        ('BigDean', 200, 150, 80),
        ('ULINE', 85.05, 127, 69.85),
    ):
        g = min(.12, .07*largo*alto/(127*69.85))
        extra = .004 if nombre == 'Igloo' else 0
        par = replace(base.GEL, masa=2*gramos/1000, barrera=g)
        yield nombre, replace(par, pared=.025-extra), replace(par, pared=.040-extra)
    yield 'OM05P', base.PCM, replace(base.PCM, pared=.040, enlace=0)


def resultados():
    for nombre, b, a in opciones():
        small = base.corte(b)
        large = base.corte(a, ua=grande.UA, cap=grande.C)
        yield nombre, b.barrera, small, large


if __name__ == '__main__':
    for nombre, g, b, a in resultados():
        print(nombre, round(g, 5), 'W/K, B y A (s, s bajo 2, mínima)', b[:3], a[:3])
