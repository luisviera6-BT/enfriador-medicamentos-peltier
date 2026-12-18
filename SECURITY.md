# Seguridad del prototipo

> **Proyecto abierto de ingeniería en fase de validación. NO es dispositivo médico certificado.** Rendimiento térmico basado en simulación numérica pendiente de ensayo real en banco. Nunca usar con insulina, vacunas o biológicos críticos sin termómetro independiente calibrado y validación previa.

## Energía

- **110 V CA.** Utilizar una fuente comercial aislada, cerrada, con tierra de protección, interruptor y fusible de fábrica. Mantenerla seca y fuera del recinto. No abrirla ni intervenir la red. Encargar la revisión eléctrica a personal cualificado. Desenchufar todas las entradas antes de intervenir.
- **Auto de 12 V.** Verificar la capacidad continua de la toma auxiliar y su polaridad. Excluir sistemas de 24 V. Usar fusible de 5 A en el macho, TVS automotriz, protección inversa y corte físico a 11,8 V. Verificar la respuesta del conjunto a los transitorios previstos y la tensión residual admisible aguas abajo. Un TVS aislado puede resultar insuficiente. Desconectar durante el arranque. No usar por tiempo prolongado con motor apagado. El umbral no garantiza poder arrancar. Nunca mantener el motor encendido en un recinto cerrado.
- **Batería.** Usar paquete protegido con BMS y fusible en origen, fijarlo contra desplazamientos y cargarlo fuera del equipo con cargador compatible. Retirar de servicio ante daño, hinchazón o calor anormal.
- No conectar fuentes directamente entre sí. La caja tiene una sola entrada de 12 V. Cambiar de cable con ambas alimentaciones desconectadas. Reponer el fusible del nicho solo por otro de 5 A. Dimensionar conductores, bornes y protecciones por corriente, caída de tensión y temperatura. Evitar placas de pruebas sin soldadura en potencia. No aumentar fusibles para evitar disparos.

## Calor y carga

Mantener libres la entrada derecha y las salidas frontal y trasera. Limitar el uso al banco. Probar los ojales en un útil fijo. No se ha ensayado la retención en choque. Separar humedad, electrónica y superficies calientes. Ante olor, condensación en circuitos, conector caliente, ventilador detenido o alarma de fallo, interrumpir el ensayo y aislar la energía de forma segura. No puentear cortes ni rearmar hasta identificar la causa y dejar enfriar.

Usar agua como carga testigo. El equipo solo enfría. El control puede perder cobertura por gradientes, sensor desprendido, reinicio o fallo eléctrico. Sin alimentación tampoco hay alarma local ni LED. La caja no tiene pantalla, por lo que sin celular solo se dispone del LED y del buzzer. Utilizar registro independiente con batería. Si un producto real sufre una excursión o se desconoce su historial, separarlo y consultar al responsable sanitario con el registro y los requisitos del producto antes de decidir su uso.

## Comunicaciones

Usar solo en un entorno controlado. Cualquier cliente BLE cercano puede enviar órdenes. El AP admite CORS abierto, por lo que otras páginas podrían acceder al equipo desde un celular unido al AP. Cerrar otras páginas y desconectar la red al terminar. Desconectar el celular no apaga el equipo. El tráfico HTTP local carece de cifrado de aplicación. No incluir información personal ni publicar credenciales. Comunicar fallos al responsable del proyecto de forma privada con versión, condiciones y medidas reproducibles sin datos sensibles.
