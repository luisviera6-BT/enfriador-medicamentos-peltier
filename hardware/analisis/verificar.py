"""Verificación condicional v4. N, mm, MPa. Ejecutar con python3 -B."""
import csv
import sys
from pathlib import Path
from math import pi
import numpy as np
from scipy.optimize import brentq
import matplotlib.pyplot as plt

DIR = Path(__file__).resolve().parent
IMG = DIR.parents[1]/'docs/img/esfuerzos'
sys.path.insert(0,str(DIR.parent/'madera'))
sys.path.insert(0,str(DIR.parent/'3d_print'))
from generar_madera import paneles, grande
from generar_piezas_3d import limpio


def masas(mayor=False):
    area = 0
    for _,n,l,h,cortes in (grande if mayor else paneles):
        area += n*(l*h-sum(a[2]*a[3] if len(a)==4 else pi*a[2]**2/4 for a in cortes))
    with (DIR.parent/'3d_print/stl/piezas.csv').open() as f:
        imp = sum(float(r['gramos_lote']) for r in csv.DictReader(f)
                  if r['pieza'] not in ('bandeja_pasiva','guia_tabique','rack_grande_13x75',
                                         'bandeja_viales' if mayor else 'rack_grande_13x100'))
    if mayor:
        return {'Tableros':area*9*.00065,'XPS':(.247*.274*.210-.176*.134*.130)*32000,
                'Impresos':imp,'Kit y ventiladores':480,'Control y cables internos':200,
                'Herrajes y eslinga':300,'PE y acabados':160,'Tubos y agua':520,'PCM con bolsas':220}
    return {'Tableros': area*9*.00065,'XPS':(.22*.18*.19-.14*.10*.11)*32000,
            'Impresos':imp,'Kit y ventiladores':480,'Control y cables internos':200,
            'Herrajes y eslinga':250,'PE y acabados':110,'Viales y agua':320}


def viga(F,L,b,h,n=32):
    """Elementos Hermite simplemente apoyados, carga central nodal."""
    a = L/n
    k = 4500*b*h**3/(12*a**3)*np.array([
        [12,6*a,-12,6*a],[6*a,4*a*a,-6*a,2*a*a],
        [-12,-6*a,12,-6*a],[6*a,2*a*a,-6*a,4*a*a]])
    K = np.zeros((2*n+2,2*n+2))
    for i in range(0,2*n,2):
        K[i:i+4,i:i+4] += k
    u = np.zeros(len(K))
    f = np.zeros_like(u)
    f[n] = -F
    libres = np.delete(np.arange(len(K)),[0,2*n])
    u[libres] = np.linalg.solve(K[np.ix_(libres,libres)],f[libres])
    M = [-(k@u[i:i+4])[1] for i in range(0,2*n,2)]+[0]
    assert np.isclose(max(np.abs(M)),F*L/4)
    return np.outer(np.linspace(-1,1,41),M)*6/(b*h*h),abs(u[n])


def impacto(peso,A,h,mu):
    def energia(e):
        l = 1-e
        return A*h*mu*(l*l+2/l-3)/2000
    e = brentq(lambda x: energia(x)-peso*(.8+h*x/1000),0,.999)
    return e,energia(.2),A*mu*((1-e)**-2-(1-e))


def guardar(fig,nombre):
    ruta = IMG/(nombre+'.png')
    for dpi in range(130,180):
        fig.savefig(ruta,dpi=dpi)
        if limpio(ruta.read_bytes()):
            break
    assert limpio(ruta.read_bytes())
    plt.close(fig)


def verificar(mayor):
    sufijo = '_grande' if mayor else ''
    luz,ancho,fondo,brazo = (274,106,292,230) if mayor else (180,56,198,160)
    m = masas(mayor)
    W = sum(m.values())*.00981
    print(m,sum(m.values()),W)
    fig,axes = plt.subplots(2,2,figsize=(9,5),layout='constrained')
    filas = []
    def caso(nombre,fs1,fs2,meta=2.5):
        filas.append([nombre,round(fs1,2),round(fs2,2),meta,'OK' if fs2>=meta else 'FALLA'])
    for ax,(nombre,F,L,b,meta) in zip(axes.flat,[
            ('Piso 3 g',3*W,luz,240,2.5),('Puente 5 g',5*W/2,78,ancho,3),
            ('Puente lateral 3 g',3*W/2,78,ancho,3),('Piso sobre asa',2*W,luz,fondo,3)]):
        s,d = viga(F,L,b,9)
        print(nombre,d)
        caso(nombre,16/abs(viga(F,L,b/2,9)[0]).max(),16/abs(s).max(),meta)
        im = ax.imshow(s,aspect='auto',extent=(0,L,-4.5,4.5),cmap='RdBu_r',vmin=-6,vmax=6)
        ax.set(title=nombre,xlabel='Luz (mm)',ylabel='Fibra (mm)')
    fig.colorbar(im,ax=axes,label='Tensión normal (MPa)')
    guardar(fig,'flexion'+sufijo)
    for g in (5,3):
        def margen(ancho):
            return 16/abs(viga(g*W,78,ancho,9)[0]).max()
        caso(f'Puente único {g} g',margen(ancho/2),margen(ancho),3)
    # Un extremo puede recibir todo el esfuerzo de izado.
    caso('Asa cosida',150/(2*W),500/(2*W),3)
    F = 5*W/2
    caso('Apoyo madera M4',8*4*9/(2*F),8*4*18/F,3)
    caso('Corte M4',100*8.78/(2*F),100*8.78/F,3)
    caso('Rosca a tracción',180*8.78/(300+2*F),180*8.78/(150+F),3)
    caso('Apriete arandela',4*pi*(10**2-4.5**2)/4/(300+2*F),
         4*pi*(22**2-4.5**2)/4/(150+F),3)
    caso('Cola piso 3 g',.5*luz*9/(3*W),.5*luz*18*2/(3*W))
    caso('Tapa 50 N',16*60*9**2/(6*50*fondo),16*180*9**2/(6*50*fondo))
    T = 50*fondo/brazo
    caso('Tope textil',100/T,500/T)
    caso('Pasador bisagra',100*pi*3**2/4/50,100*pi*3**2/4/(50+T))
    caso('Hoja en tope',180*45*1**2/6/((50+T)*8),180*45*1.5**2/6/((50+T)*8))
    caso('Atasco hoja',180*45*1**2/6/(50*fondo),180*45*1.5**2/6/(50*fondo))
    caso('Atasco apoyo M4',8*4*9/((50*fondo)/12),8*4*18/((50*fondo)/12))
    fig,ax = plt.subplots(figsize=(8,3.6),layout='constrained')
    for nombre,A,h in [('Esquina',33**2,3),('Pata',1600,20),('Cuatro patas',6400,20)]:
        for mu in (11.2,6.72):
            e,U,P = impacto(W,A,h,mu)
            print(nombre,mu,e,U,P)
            caso(nombre+' G '+str(mu),.2/impacto(W,A,h/2,mu)[0],.2/e)
        x = np.linspace(0,.78,261)
        ax.plot(x*100,A*h*6.72*((1-x)**2+2/(1-x)-3)/2000,label=nombre)
    ax.axhline(.8*W,color='black',ls='--',label='Energía inicial')
    ax.axvline(20,color='black',ls=':',label='Límite funcional')
    ax.set(xlabel='Compresión (%)',ylabel='Energía (J)',ylim=(0,85),title='TPU reducido al 60 % del módulo inicial')
    ax.legend()
    guardar(fig,'impacto'+sufijo)
    with (DIR/('resultados'+sufijo+'.csv')).open('w') as f:
        w = csv.writer(f,lineterminator='\n')
        w.writerow('caso FS1 FS2 objetivo estado'.split())
        w.writerows(filas)


if __name__=='__main__':
    for mayor in (False,True):
        verificar(mayor)
