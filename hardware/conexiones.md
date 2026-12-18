# Esquema funcional v4

Solo banco con fuente limitada y personal cualificado. Revisar [seguridad](../SECURITY.md). No conectar al vehículo hasta validar los transitorios, la protección y la retención. La fuente de red debe ser aislada, cerrada y externa, de 12 V y 5 A con protección de salida. No intervenir la red.

| Rama | Conexión |
|---|---|
| Entrada | Un único jack de 2,1 mm, positivo central. Alternar fuente y toma de encendedor con ambas desconectadas. Exigir 5 A CC continuos en conectores, portafusibles y cable |
| Vehículo | Fusible de 5 A junto al positivo de la toma, cable doble de cobre de 16 AWG. Confirmar respuesta a corto del fusible en CC |
| Nicho | Segundo fusible de 5 A en positivo, protección inversa, TVS y desconexión física por tensión baja a 11,8 V. Retorno común en estrella. Verificar protección antes de montar las placas |
| Bus protegido | Ventiladores continuos aptos para 12 a 14,4 V y LM2596 a 5 V para ESP32 y alarma. Evitar alimentación simultánea por USB |
| Potencia | Positivo del bus por NC de 60 °C a entrada positiva de XL4015 CC/CV. Módulo D4184 en retorno de entrada del XL4015. Salida del regulador exclusivamente al TEC. Aislar la salida y evitar retornos paralelos |
| GPIO25 | Permiso digital al módulo MOSFET optoaislado compatible con 3,3 V, con resistencia de 10 kΩ a masa en la entrada lógica. Verificar apagado al arrancar |
| GPIO26 | Consigna de diagnóstico 0 o 255, sin conexión externa. El XL4015 fija 3 A, sin modulación de la alimentación |
| GPIO32 | DS18B20 a 3,3 V en la carga testigo, línea de datos con 4,7 kΩ a 3,3 V |
| GPIO33, 34, 35 | Aire y dos puntos del disipador caliente. Cada NTC B3435 de 10 kΩ a masa y resistencia de 10 kΩ a 3,3 V |
| GPIO36 | Divisor de 51 kΩ arriba y 10 kΩ abajo para medir el bus |
| GPIO16 y 17 | LED bicolor de cátodo común con 330 Ω por ánodo |
| GPIO27 | Entrada del módulo de alarma activa, comprobar compatibilidad lógica antes de conectar |

Ajustar el XL4015 con carga ficticia, límite de tensión de 9 V y corriente de 3 A. Verificar al encender que no hay sobreimpulso. Medir corriente real, polaridad de la cara fría y calentamiento de conectores. Confirmar que el NC interrumpe corriente continua y que el módulo MOSFET no se activa con la entrada flotante. Los componentes de protección vehicular siguen pendientes de selección y ensayo. Consultar [control](../docs/control-y-seguridad.md).

## Variante opcional USB-C PD

[Esquema funcional](electrico.svg) · [Potencia y perfiles](../docs/opcion_usb_c.md) · [Nicho](planos/planos_enfriador_3d_lam6.svg). El USB de programación del ESP32 queda desconectado. El puerto del nicho es una entrada independiente de energía. No conectar D+, D− ni I²C al controlador.

1. Con todo desconectado, separar del bus el positivo que sale de las protecciones del jack. Llevarlo a VIN1 del Pololu 5398. Conservar fusibles, polaridad, TVS y corte de 11,8 V en esa rama.
2. En el Adafruit 5807 abrir el puente de 5 V y cerrar solo el de 20 V entre los de tensión. Dejar abiertos 1 A y 2 A para pedir 3 A. Desde V+ pasar por el fusible axial de 3 A CC junto al módulo hacia IN+ del **segundo** XL4015. Conectar GND a IN−. Verificar el contrato a la salida del trigger antes de acoplar la carga en el banco.
3. Con carga ficticia ajustar el reductor PD a 12,5 V y límite de 3 A. Confirmar regulación y refrigeración a 2,7 A sostenidos. Llevar OUT+ a VIN2. Usar VIN1 y VIN2 directos según ficha para omitir las resistencias de reparto. Unir VOUT del OR al bus original, incluidos el divisor y las protecciones térmicas de carga. Retornos comunes en estrella salvo el retorno conmutado del XL4015 base. Nunca aplicar VBUS al bus de 12 V ni unir positivos antes del OR.
4. Verificar por separado las dos entradas, medir caída y corriente inversa hacia la inactiva. El OR favorece la tensión más alta y puede repartir corriente si son próximas. No garantiza prioridad ni continuidad. Probar el jack bajo carga por el escaso margen a 11,8 V. Verificar que la rama PD mantiene al menos 12,3 V en el bus para rearmar. Confirmar con instrumentos el arranque, el rizado, la pausa de 5 W y la pérdida de contrato.

Si el banco negocia otra tensión, desconectar la rama. Los puentes no certifican el contrato ni cortan automáticamente todas las tensiones incompatibles. El fusible protege el cableado dentro de su curva, no limita la tensión. Verificar capacidad de interrupción y coordinación con la fuente. Para uso autónomo falta incorporar y ensayar una desconexión por contrato inválido y sobretensión ante fallo del reductor. No confiar en el ESP32 para bloquear la llegada de 20 V. Mantener el banco externo, ventilado y dentro de las condiciones de su fabricante.
