"""Banco a 30 °C. Cribado paramétrico de dos tamaños y alternativas de potencia."""
from dataclasses import replace
if __package__:
    from . import autonomia_pasiva as pasiva
    from .simulacion import modulo
    from .usb_c import duracion
else:
    import autonomia_pasiva as pasiva
    from simulacion import modulo
    from usb_c import duracion


def u(mm):
    return 1/(mm/1000/.033+.009/.13)


x,y,z = .216,.204,.170
UA = y*z*(u(31)+u(40))+2*x*(y+z)*u(40)+.035
C = 4.18*220+230+80+250  # reserva adicional para rack y tubos


def corrida(i=3,n=1,escala=1,rh=.38,rc=1.3,ml=220):
    # R inversa al área de las ramas, K proporcional. Cada kit disipa por separado.
    def punto(t,a):
        q,h,v = modulo(t,30,a/escala,rh*escala,rc*escala)
        return q*escala,v
    def neto(t):
        return n*(punto(t,i)[0]-.7)-UA*(30-t)
    eq = neto(0)/(neto(0)-neto(1))
    q,v = punto(6,i)
    serie = []
    t,activo,entrada = 30,False,None
    for s in range(28800):
        if entrada is None and t<=8:
            entrada = s
        activo = t>=7 or (activo and t>5)
        a = i if activo else 0
        frio,volt = punto(t,a)
        bus = 2+n*(3+a*volt/.9)
        serie.append((t,activo,bus,(bus+.5)/.9))
        t += (UA*(30-t)+.7*n-n*frio)/(C+80*(n-1)+4.18*(ml-220))
    print(i,n,escala,rh,rc,ml,'eq, COP, Q6, s, T60, Wh1, pico, Wh8, rango últimas 5 h',
          eq,q/(i*v),q,entrada,serie[3600][0],sum(r[2] for r in serie[:3600])/3600,
          max(r[2] for r in serie),sum(r[2] for r in serie)/3600,
          min(r[0] for r in serie[10800:]),max(r[0] for r in serie[10800:]))
    return serie


def con_pcm():
    par = replace(pasiva.PCM,enlace=0,pared=.04)
    t,h,wh,entrada = 30,0,0,None
    activo = False
    for s in range(28800):
        if entrada is None and t<=8:
            entrada = s
        activo = t>=7 or (activo and t>5)
        i = 3 if activo else 0
        a,b = pasiva.flujos(t,par.temperatura(h),par,i,True,ua=UA)
        wh += (5+i*modulo(t,30,i)[2]/.9)/3600
        t += a/C
        h += b
        if s+1 in (3600,28800):
            print('Con PCM, s, entrada, T, Wh, T de bolsas',s+1,entrada,t,wh,par.temperatura(h))


if __name__=='__main__':
    print('UA, C',UA,C)
    for i in (2.5,2.8,3.5):
        corrida(i)
    for k in (10/6,15/6):
        corrida(4,escala=k)
    corrida(2.5,2)
    corrida(3,2)
    corrida(rh=.55,rc=1.8)
    corrida(ml=150)
    serie = corrida()
    indices = [s for s in range(1,len(serie)) if serie[s][1] and not serie[s-1][1]]
    ciclos = serie[indices[0]:indices[-1]]
    media = sum(r[3] for r in ciclos)/len(ciclos)
    print('Bus, PD, pico PD',media*.9-.5,media,max(r[3] for r in serie))
    for ah in (20,27):
        for v in (3.6,3.7):
            wh = ah*v*.85
            print(ah,v,wh/media,duracion(serie,wh))
    for par in (None,pasiva.GEL,replace(pasiva.PCM,enlace=0,pared=.04),replace(pasiva.GEL,barrera=4)):
        print('Corte',pasiva.corte(replace(par,pared=.04) if par else None,ua=UA,cap=C))
    con_pcm()
