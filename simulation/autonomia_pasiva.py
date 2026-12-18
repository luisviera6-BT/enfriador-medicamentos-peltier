"""Balance de entalpía en J, s y °C. Parámetros de banco en docs/autonomia_pasiva.md."""
from dataclasses import dataclass, replace
if __package__:
    from .simulacion import UA, modulo
else:
    from simulacion import UA, modulo

C = 4.18*220 + 230 + 80
AREA = 2*.160*.130
UA_HUECOS = AREA/(.040/.033 + .009/.13)


@dataclass(frozen=True)
class Par:
    masa: float  # kg
    fase: float
    latente: float  # J/kg
    solido: float
    liquido: float
    inicio: float
    pared: float  # m de XPS
    enlace: float  # W/K al bloque frío
    barrera: float  # W/K a la carga

    def temperatura(self, h):
        return self.fase + (min(h, 0)/self.solido +
                            max(h-self.masa*self.latente, 0)/self.liquido)/self.masa


PCM = Par(.2, 5, 213000, 3860, 5950, 5, .035, .32, .12)
GEL = Par(.1701, 0, 335000, 2100, 4180, -18, .025, 0, .07)


def flujos(t, p, par, i, red, rh=2, rc=5, ua=UA):
    """Nodo sin inercia en la cara fría, dos rutas en paralelo."""
    if red:
        rh, rc = .38, 1.3
    g = par.enlace if par else 0
    r = 1/(1/rc + g)
    mezcla = r*(t/rc + g*p)
    q = modulo(mezcla, 30, i, rh, r)[0]
    cara = mezcla - r*q
    pared = AREA/(par.pared/.033 + .009/.13) if par else 0
    intercambio = par.barrera*(t-p) if par else 0
    directo = (ua-UA_HUECOS if par else ua)*(30-t)
    carga = directo + .7*red - (t-cara)/rc - intercambio
    bolsa = pared*(30-p) + intercambio - g*(p-cara)
    assert abs(carga+bolsa-(directo+pared*(30-p)+.7*red-q)) < 1e-8
    return carga, bolsa


def corte(par=None, t=6, dt=1, rh=2, rc=5, ua=UA, cap=C):
    h = par.masa*par.solido*(par.inicio-par.fase) if par else 0
    primero = None
    riesgo = 0
    minimo = t
    s = 0
    while s < 86400:
        if primero is None and not 2 <= t <= 8:
            primero = s
        if t > 8:
            return primero, riesgo, minimo, s, h
        if t < 2:
            riesgo += dt
        minimo = min(t, minimo)
        p = par.temperatura(h) if par else t
        a, b = flujos(t, p, par, 0, False, rh, rc, ua)
        h += dt*b
        t += dt*a/cap
        s += dt
    raise RuntimeError('Sin salida en 24 h')


def recarga(par=PCM, bajo=5, alto=7, dt=1, completa=True):
    # Carga a 8 °C. Fusión completa a 5 °C o estado al primer cruce de 8 °C.
    h = (par.masa*par.latente if completa else corte(par, dt=dt)[4])
    h *= 271000/par.latente
    congelacion = replace(par, latente=271000)
    t = 8
    activo = False
    s = 0
    minimo = t
    while s < 200*3600:
        activo = t >= alto or (activo and t > bajo)
        a, b = flujos(t, congelacion.temperatura(h), par, 3 if activo else 0, True)
        t += dt*a/C
        minimo = min(minimo, t)
        h += dt*b
        s += dt
        if h <= 0:
            return s, minimo
    return None, minimo


def mantener(par=PCM):
    """Desde la primera pausa, fracción sólida mínima durante un día."""
    t, h, pico = 5, 0, 0
    activo = False
    for _ in range(86400):
        activo = t >= 7 or (activo and t > 5)
        a, b = flujos(t, par.temperatura(h), par, 3 if activo else 0, True)
        t += a/C
        h += b
        pico = max(pico, h)
    return max(0, 1-pico/(par.latente*par.masa))


if __name__ == '__main__':
    for par in (None, GEL, PCM):
        print('Corte, segundos hasta salida, bajo 2, mínima, hasta 8 y J', corte(par))
        print('Inicio 5 y 7, con resistencias forzadas, paso 0.5 s',
              *(corte(par,t)[0] for t in (5,7)), corte(par,rh=.38,rc=1.3)[0], corte(par,dt=.5)[0])
    print('Gel a 0 °C', corte(replace(GEL,inicio=0)))
    print('Contacto accidental', corte(replace(GEL,barrera=4)))
    for g in (.16, .32, .4):
        print('G y fracción sólida mínima en 24 h', g, mantener(replace(PCM,enlace=g)))
        for lo, hi in ((5,7),(3,4)):
            for total in (True,False):
                print('Recarga, G, límites, total, segundos y mínima',g,lo,hi,total,
                      recarga(replace(PCM,enlace=g),lo,hi,completa=total))
