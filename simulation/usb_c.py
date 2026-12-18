"""Consumo PD del caso nominal v4. Ejecutar desde la raíz con python3 -B simulation/usb_c.py."""
if __package__:
    from .simulacion import UA, modulo, simular
else:
    from simulacion import UA, modulo, simular

# Guardar cada segundo para medir ciclos completos y el agotamiento entre muestras.
def perfil():
    t, activo = 30., False
    serie = []
    for _ in range(8*3600):
        activo = t >= 7 or (activo and t > 5)
        i = 3 if activo else 0
        q, _, v = modulo(t, 30, i)
        bus = 5 + i*v/.90
        serie.append((t, activo, bus, (bus+.5)/.90))
        t += (UA*(30-t)+.7-q)/(4.18*220+230+80)
    return serie


def duracion(serie, wh):
    for s, (_, _, _, pd) in enumerate(serie):
        if wh <= pd/3600:
            return s/3600 + wh/pd
        wh -= pd/3600
    raise ValueError("Ampliar ventana de cálculo")


if __name__ == '__main__':
    serie = perfil()
    minutos, ref = simular(30, segundos=len(serie))
    assert all(abs(serie[60*k][0]-fila[1]) < 1e-8 for k, fila in enumerate(minutos[:-1]))
    assert abs(sum(r[2] for r in serie)/3600-ref['energia_Wh']) < 1e-8
    entrada = next(s for s,r in enumerate(serie) if r[0] <= 8)
    assert entrada == ref['entrada_s']
    inicios = [s for s in range(1,len(serie)) if serie[s][1] and not serie[s-1][1]]
    estable = serie[inicios[0]:inicios[-1]]
    pausa = next(s for s,r in enumerate(serie) if not r[1])
    pd_estable = sum(r[3] for r in estable)/len(estable)
    print('Ciclos, límites en s',len(inicios)-1,inicios[0],inicios[-1])
    for nombre, tramo in [('Hasta 8 °C',serie[:entrada]),('Hasta primera pausa',serie[:pausa]),('Conservación',estable)]:
        print(nombre, len(tramo),'s, activos',sum(r[1] for r in tramo),'s, fracción activa',sum(r[1] for r in tramo)/len(tramo))
        for j in [2,3]:
            w = [r[j] for r in tramo]
            media = sum(w)/len(w)
            print('bus' if j==2 else 'PD','W media, pico, Wh', media,max(w),sum(w)/3600)
            if j == 2:
                print('TEC W', (media-5)*.9)
    for ah in [20,27]:
        for v in [3.6,3.7]:
            wh = ah*v*.85
            h = duracion(serie,wh)
            print(ah,v,'Wh PD, h medias en frío, totales, en banda desde caliente',
                  wh,wh/pd_estable,h,h-entrada/3600)
