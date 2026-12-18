"""Balance v4 por segundo. Un convertidor CC independiente por módulo."""
import csv
from pathlib import Path

# Superficies en plano medio del aislante y suplemento para juntas.
x, y, z = .180, .140, .150
UA = 2*(x*y+x*z+y*z)/(.040/.033+.009/.13)+.035


def modulo(t, ambiente, i, rh=.38, rc=1.3):
    a = .05*i
    b = a*(t+273.15)-i*i
    d = 1+rc*a
    salto = ((ambiente-t+2*rh*i*i)*d+(rh+rc)*b)/((1-rh*a)*d+.55*(rh+rc))
    q = (b-.55*salto)/d
    v = 2*i+.05*salto
    h = q+i*v
    assert abs(ambiente+rh*h-(t-rc*q)-salto)<1e-8
    return q,h,v


def simular(ambiente=20, ml=220, voltios=12, ah=10, n=1, rh=.38, rc=1.3, ua=UA, segundos=3600):
    if not (12 <= voltios <= 14.4 and 15 <= ambiente <= 40 and 100 <= ml <= 600 and ah > 0 and n in (1,2)):
        raise ValueError("Fuera del dominio de cálculo")
    t = ambiente
    activo = False
    entrada = None
    pico = disipacion = energia = 0
    filas = []
    for s in range(segundos+1):
        if entrada is None and 2 <= t <= 8:
            entrada = s
        activo = t >= 7 or (activo and t > 5)
        i = 3 if activo else 0
        q,h,v = modulo(t,ambiente,i,rh,rc)
        p = 2+n*(3+i*v/.9)
        pico = max(pico,p)
        disipacion = max(disipacion,n*h)
        if s%60 == 0:
            filas.append([s//60,t,i,v if activo else 0,n*q,n*h,p/voltios,p,p/.88,energia/.88])
        if s < segundos:
            energia += p/3600
            t += (ua*(ambiente-t)+.7*n-n*q)/(4.18*ml+230+80*n)
    return filas,dict(entrada_s=entrada,pico_A=pico/voltios,calor_W=disipacion,
                      bus_W=pico,energia_Wh=energia,fuente_W=1.25*pico,toma_W=pico/.88,
                      toma_Wh=energia/.88,bateria_h=12.8*ah*.8/pico)


def comparar():
    for n in (1,2):
        for rh,rc in [(.38,1.3),(.55,1.8)]:
            def neto(t):
                return n*(modulo(t,30,3,rh,rc)[0]-.7)-UA*(30-t)
            # Función afín con parámetros constantes.
            eq = neto(0)/(neto(0)-neto(1))
            q,h,v = modulo(6,30,3,rh,rc)
            f,r = simular(30,n=n,rh=rh,rc=rc)
            largo,res = simular(30,n=n,rh=rh,rc=rc,segundos=14400)
            print(n,rh,'UA, equilibrio, COP6, Q6, minuto60, entrada, Wh, pico, final',
                  UA,eq,q/(3*v),q,f[-1][1],res['entrada_s'],r['energia_Wh'],r['bus_W'],largo[-1][1])


if __name__ == "__main__":
    filas,resumen = simular(30)
    with Path(__file__).with_name("curvas_110v_12v.csv").open("w",newline="") as archivo:
        salida = csv.writer(archivo,lineterminator="\n")
        salida.writerow("min,carga_C,modulo_A,aplicada_V,frio_W,calor_W,bus_A,bus_W,toma_W,toma_Wh".split(","))
        for fila in filas:
            salida.writerow([fila[0], *(f"{x:.2f}" for x in fila[1:-1]), f"{fila[-1]:.3e}"])
    comparar()
    for rh, rc in ((.38, 1.3), (.55, 1.8), (.70, 2.4)):
        serie, datos = simular(30, rh=rh, rc=rc, segundos=8*3600)
        temperaturas = [fila[1] for fila in serie[180:]]
        print("8 h, Rh, Rc, entrada s, extremos desde 3 h, Wh CC",
              rh, rc, datos["entrada_s"], min(temperaturas), max(temperaturas), datos["energia_Wh"])
