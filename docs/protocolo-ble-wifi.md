# Control móvil del ESP32

## Preparar la placa

1. Usar el [firmware](../firmware/esp32_ble_wifi/enfriador_medicinas_esp32.ino) con OneWire, DallasTemperature y Arduino-ESP32 3.x para ESP32 Dev Module clásico. Para el IDE, copiar el contenido de la carpeta a una carpeta privada llamada `enfriador_medicinas_esp32`, de modo que coincida con el archivo principal. Elegir una partición amplia para la aplicación con espacio de sistema de archivos. No se ha verificado el tamaño compilado.
2. Copiar [config.example.h](../firmware/esp32_ble_wifi/config.example.h) a `config.h` junto al sketch. Solo allí sustituir `CAMBIAR_CREDENCIAL_WIFI` por una credencial única de 12 a 63 caracteres ASCII. Con el marcador o longitud inválida solo queda BLE como radio de control. El firmware no usa pantalla ni pulsadores. El único indicador local es el LED bicolor de GPIO16 y GPIO17.
3. Para servir la PWA directamente, copiar [controller.html](../controller.html) con el nombre local `index.html`, [manifest.json](../manifest.json), [icon.svg](../icon.svg) y [sw.js](../sw.js) en `data/` junto al sketch y cargar esa imagen LittleFS con la misma tabla de particiones. En la copia local de manifest.json, cambiar start_url a `./index.html`. La API funciona incluso sin archivos. Abrir `http://192.168.4.1/` tras conectar al AP. El trabajador de caché solo se registra en HTTPS.
4. Ensayar primero sin potencia según [control y seguridad](control-y-seguridad.md). Arranca apagado. Conectar un solo operador. La última orden válida de cualquier interfaz prevalece, sin anular los bloqueos. Verificar siempre el estado devuelto. Una pérdida de radio no borra la orden.

## Qué se ve en el celular

| Dato | Origen |
|---|---|
| Temperatura de carga, aire y dos puntos de la base caliente | Característica 1 o campo `t` |
| Tensión del bus de 12 V o de la batería conectada | Característica 2 o campo `mv` |
| Alertas, incluida la salida de 2–8 °C | Bits de avisos |
| Potencia del Peltier | Estimada en la PWA con la consigna PWM y las temperaturas. No se mide corriente |
| Histórico | Gráfica y CSV de la sesión en la PWA. Con Wi-Fi, además `/api/log.csv` del equipo |

El LED del nicho resume lo mismo sin celular. Verde fijo es encendido, verde intermitente es un cliente BLE o una estación Wi-Fi conectados, rojo fijo es carga o aire fuera de 2–8 °C y rojo intermitente es bloqueo o baja tensión.

## Bluetooth Low Energy

Desde HTTPS, seleccionar Bluetooth y pulsar Conectar. Autorizar el dispositivo Enfriador-Medicinas. Si falta Web Bluetooth elegir Wi-Fi o Demo. Cada valor GATT es JSON compacto UTF-8 sin terminador. Suscribirse a las tres notificaciones, emitidas en orden aproximadamente cada segundo. Los valores caben en 20 bytes. El estado cierra el conjunto. No hay garantía de entrega atómica.

| UUID de 128 bits | Operación | Ejemplo |
|---|---|---|
| `cab10000-72ab-4c21-a540-2184abc012ef` | Servicio | Enfriador |
| `cab10001-72ab-4c21-a540-2184abc012ef` | Temperaturas READ / NOTIFY | `[53,51,320,324]` |
| `cab10002-72ab-4c21-a540-2184abc012ef` | Bus READ / NOTIFY | `12800` |
| `cab10003-72ab-4c21-a540-2184abc012ef` | Estado READ / NOTIFY | `[2,255,0,12000]` |
| `cab10004-72ab-4c21-a540-2184abc012ef` | Modo WRITE con respuesta | `"MEDICINAS_2_8C"` |

Temperaturas en décimas de °C en orden carga, aire, base caliente A y B. El código 999 marca una lectura inválida. Voltaje en mV del bus, sin identificar la fuente conectada. Estado en orden modo, PWM de 0 a 255, avisos y milisegundos desde arranque módulo 1000000. Modo 0 = `"APAGADO"`, 1 = `"ENFRIAR"`, 2 = `"MEDICINAS_2_8C"`. Escribir la cadena exacta con comillas. El equipo ignora órdenes BLE desconocidas.

Los avisos se suman por bits. 1 indica sonda inválida, 2 base a 70 °C o más, 4 anticongelación, 8 sobretensión, 16 baja tensión, 32 aire o carga fuera de banda y 64 fallo de PWM. Los bits 1, 2, 4, 8 y 64 quedan retenidos hasta reinicio supervisado. La consigna no mide la corriente real.

## Punto de acceso local

SSID `Enfriador-Medicinas-AP`, dirección `http://192.168.4.1`. La PWA admite otra IPv4. Desde GitHub Pages, HTTPS puede bloquear HTTP por contenido mixto o acceso a red local incluso con CORS. Instalar desde HTTPS permite usar la caché tras la primera carga, pero puede persistir el bloqueo. Usar la copia servida por el ESP32. La API nunca se almacena en caché.

- `GET /api/status` devuelve por ejemplo `{"t":[53,51,320,324],"mv":12800,"modo":"MEDICINAS_2_8C","pwm":255,"avisos":0,"ms":12000}`. Mismas unidades, con milisegundos de arranque de 32 bits.
- `POST /api/mode` requiere Content-Type application/json y la misma cadena JSON exacta de BLE. Responde 202 con `true` si aceptada o 400 con `false` si inválida.
- `GET /api/log.csv` entrega hasta 600 muestras recientes en RAM, con décimas de grado y mV. Un reinicio borra el registro. Las transferencias pueden crear huecos. El CSV de sesión del navegador guarda hasta 7200 lecturas en °C y V, con fecha UTC del celular y campo vacío en sondas inválidas.

BLE no autentica al operador. HTTP usa CORS abierto con OPTIONS. Restringir el entorno de pruebas según [seguridad](../SECURITY.md). La PWA descarta lecturas vencidas tras unos 4,5 s con la página activa. No sustituye al registrador independiente.

## Entrada USB-C opcional

El HUSB238 negocia con el banco por hardware. El ESP32 y la PWA conservan los mismos mensajes, modos y avisos. Los mV son del bus después del OR. No indican el perfil PD, la fuente activa, los Wh restantes ni el tiempo de autonomía. La calculadora de batería de la aplicación usa otras hipótesis. Para este accesorio consultar la [tabla USB-C](opcion_usb_c.md). Si se interrumpe la alimentación, volver a enlazar y comprobar el modo antes de continuar.
