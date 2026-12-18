# Control y límites

## Preparación

Usar el ESP32 clásico WROOM-32 con Arduino-ESP32 3.x, BLE del núcleo y partición con espacio suficiente para ambas radios y LittleFS. Seguir el [protocolo](protocolo-ble-wifi.md) y la [tabla de GPIO](../hardware/conexiones.md). Programar por USB con potencia aislada. La tarea de control muestrea aproximadamente cada 400 ms por separado del servidor. El último modo persiste al perder enlace hasta nueva orden o reinicio. APAGADO inhibe TEC y mantiene ventilación, medición y el LED de estado. Silencia solo la alarma acústica local de excursión simple. La caja no lleva pantalla. Lecturas, alertas e histórico se consultan en el celular.

## Calibración

Para el DS18B20 y cada NTC, comparar con referencia calibrada a 2, 5 y 8 °C y, en las calientes, también cerca de 70 °C en bloque seco. Evitar sumergir piezas sin sellado. Esperar equilibrio. Medir el riel de 3,3 V y anotar en `referencia` su valor U en mV. Con lectura calibrada x en mV, R = 10000 x/(U − x) en ohmios. Ajustar cada beta con ln(R1/R2)/(1/T1 − 1/T2), en kelvin, y cada desplazamiento en `ajuste` con la diferencia referencia menos lectura. Repetir y registrar residuos e incertidumbre. Rechazar sondas inestables.

Comparar GPIO36 con multímetro en el bus. Multiplicar `escala` por la razón entre medición externa e indicación. Verificar a 11,8, 12,3, 13,0 y 14,4 V bajo carga. Comprobar la linealidad de ADC1 con las radios activas. El divisor y el ADC tienen tolerancias. Evitar caídas de cable que disparen el corte con la fuente doméstica. El corte físico de 11,8 V protege el jack. La inhibición por software observa el bus común.

## Lógica y comprobación

| Condición | Resultado esperado |
|---|---|
| MEDICINAS_2_8C con carga ≥7 °C y aire ≥4 °C | Habilitar si no hay fallos |
| ENFRIAR con carga y aire ≥4 °C | Habilitar hasta que cualquiera llegue a 3 °C |
| MEDICINAS_2_8C con carga ≤5 °C o aire ≤3 °C | Pausa con ventilación |
| Aire o carga >8 °C | Buzzer intermitente en modos activos incluso durante el enfriamiento inicial |
| Aire o carga <2 °C, disipador ≥70 °C, bus >14,8 V o sonda inválida | Bloqueo y alarma hasta reinicio supervisado |
| Bus ≤11,8 V | Inhibir hasta ≥12,3 V. El módulo de auto puede desconectar todo antes |
| Bus >13,0 V dentro del intervalo permitido | Consigna fija de 3 A mediante CC |
| Sin bloqueo, baja tensión ni excursión | LED verde, fijo sin celular e intermitente con celular conectado |
| Aire o carga fuera de 2–8 °C en cualquier modo | LED rojo fijo |
| Bloqueo o bus bajo | LED rojo intermitente |
| Apertura de bimetálico | Se corta físicamente la rama TEC. La indicación de permiso no confirma corriente |

En banco sin TEC, desconectar y cortocircuitar a masa cada nodo NTC por separado y simular extremos con resistencias. Se rechazan lecturas fuera de 160–3050 mV o temperaturas fuera de −9,9 a 99,8 °C. Barrer tensión con una fuente regulable y verificar histéresis y PWM. Comprobar el NC con calor controlado y carga ficticia. Registrar la respuesta antes de rearmar. El NC de 60 °C debe actuar antes del bloqueo electrónico de 70 °C. Probar este último con resistencias sin calentar el montaje. Un reinicio borra bloqueos de software. Una sonda desprendida que aún da lecturas plausibles puede pasar inadvertida.

Probar también la desconexión y el valor de arranque de 85 °C del sensor digital. Se bloquea por encima de 60 °C en la carga. Ver [modelo y costos](costos_v4.md).

## Prueba de la opción USB-C

Seguir el [esquema y la secuencia de banco](../hardware/conexiones.md). Medir el contrato de 20 V antes del reductor y el bus después del OR. El GPIO36 solo vigila este último. Mantener los umbrales de 11,8 y 12,3 V. Verificar que al pausar el TEC el banco no se duerma y que al reanudar no caiga el bus. Si se agota el banco, pueden perderse a la vez control, alarmas y enlace. Tras reinicio confirmar APAGADO y revisar la temperatura con instrumento independiente antes de seleccionar el modo. No hay conmutación comandada por la PWA.
