🧪 Caso Práctico: Comunicación Cliente-Servidor con
TCP y UDP
🎯 Objetivo
Comprender el proceso de establecimiento, comunicación y finalización de una conexión en TCP, y
contraste con el comportamiento no orientado a conexión de UDP.

🧩 Escenario General
Una empresa necesaria implementar un sistema interno de mensajería entre un Cliente y un Servidor dentro de
una red local. El Servidor busca peticiones en un puerto fijo (por ejemplo, 5000) y responde los mensajes
recibidos. Se implementarán dos versiones: una con TCP (confiable, orientada a conexión) y otra con UDP
(rápida, sin control de conexión).

🔗 Parte 1 -- TCP: Transmisión Confiable
TCP garantiza la entrega ordenada y sin pérdida de datos. El intercambio se realiza media una conexión
lógica entre cliente y servidor.

🧭 Etapas del Proceso
Establecimiento de Conexión -- Apretón de manos de tres vías:
Cliente envi SYN.
Servidor responde con SYN+ACK.
Cliente confirma con ACK final.
Etapa de Comunicación:
Cliente envi cosa mensaje: 'Hola Servidor, soy el Cliente TCP'.
Servidor responde: 'Mensaje recibido correctamente'.
Finalización -- Terminación en cuatro direcciones:
Cliente envi FIN.
Servidor responde ACK.
Servidor ambiental FIN.
Cliente confirma con ACK final.
⚙ Ejemplo de Comunicación TCP (Python)
Servidor TCP:
importar socket
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 5000))
servidor.escuchar(1)
print("Servidor TCP esperando conexión...")
conn, addr = server.accept()

print(f"Conectado con {addr}")
datos = conn.recv(1024).decode()
print("Mensaje recibido:", datos)
conn.sendall("Mensaje recibido correctamente".encode())
conn.close()
servidor.cerrar()

Cliente TCP:
importar socket
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 5000))
client.sendall("Hola Servidor, soy el Cliente TCP".encode())
print("Respuesta:", client.recv(1024).decode())
cliente.cerrar()

⚡ Parte 2 -- UDP: Comunicación No Confiable
UDP no establece conexión previa ni garantiza la entrega. Se usa cuando la velocidad es más importante que
la confiabilidad.

🧭 Etapas del Proceso
Medio Directo: Cliente entorno un datagrama UDP al servidor.
Recepción y Respuesta: Servidor recibe el mensaje y responde con otro datagrama.
⚙ Ejemplo de Comunicación UDP (Python)
Servidor UDP:
importar socket
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind(('localhost', 5001))
print("Servidor UDP esperando mensajes...")
datos, addr = server.recvfrom(1024)
print(f"Mensaje recibido de {addr}: {data.decode()}")
server.sendto("Mensaje recibido (UDP)".encode(), addr)
servidor.cerrar()

Cliente UDP:
importar socket
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.sendto("Hola Servidor, soy el Cliente UDP".encode(), ('localhost', 5001))
datos, _ = cliente.recvfrom(1024)
print("Respuesta:", data.decode())
cliente.cerrar()

🔍 Comparativa TCP vs UDP
Característica TCP UDP

Tipo de conexión Orientado a conexión No orientado a conexión (apretón de manos)

Confiabilidad Alta (control de Baja (sin control) errores)

Orden de entrada Garantizado No garantizado

Velocidad Menor (por control de Mayor flujo)

Casos de uso Web, correo, Streaming, VoIP, DNS, transferencia de
archivos de juegos
🧩 Actividades Prácticas
Ejecutar ambos ejemplos en equipos distintos dentro de la red local.
Analizar con Wireshark los paquetes intercambiados.
Simular pérdida de paquetes y comparables comportamientos.
Registrador tiempos de entorno/recepción y análisis diferencias.
📚 Recursos de Referencia
RFC 793 -- Protocolo de control de transmisión (TCP): https://datatracker.ietf.org/doc/html/rfc
RFC 768 -- Protocolo de datagramas de usuario (UDP): https://datatracker.ietf.org/doc/html/rfc
Referencia de filtros de pantalla de Wireshark: https://wiki.wireshark.org/DisplayFilters
Módulo de socket de Python: https://docs.python.org/3/library/socket.html
🌐 Guía: Ejecución en Red Local (127.0.0.0 o LAN)
Para realizar las pruebas de los ejemplos TCP y UDP dentro de una misma PC o en una red local, podés utilizar
la red de loopback (127.0.0.1) o las direcciones IP internas de tu red.

**Prueba en una misma PC (Loopback) *\
Usá `localhost` o `127.0.0.1` en las funciones `bind()` y `connect()`.\
Ejecutá primero el servidor, luego el cliente.\
Ambos procesos pueden correr en consolas diferentes.
\
2. **Prueba en una red local (LAN) *\
Identificá la IP local del servidor con el comando `ipconfig` (Windows) o `ifconfig` (Linux/macOS).\
Modificá el código del cliente reemplazando `'localhost'` por la IP local, por ejemplo `'192.168.0.15'`.\
Asegurate de que el **firewall** permita conexiones entrantes en los puertos 5000 (TCP) y 5001 (UDP).\
Ambos dispositivos deben estar en la misma red (por ejemplo, `192.168.0.0/24`).
**Rojo 127.0.0.0 (Loopback) *\
Es un rango reservado para la comunicación interna del equipo.\
No requiere acceso a internet ni red física.\
Útil para depurar y probar aplicaciones cliente-servidor localmente.
🔍 Guía de Uso de Wireshark
Wireshark es una herramienta de análisis de rojo que permite inspeccionar los paquetes enviados y recibidos.
Podés usarla para observar el comportamiento de TCP y UDP durante las pruebas.

🧭 Pasos Básicos:\
1. Abrí Wireshark y seleccioná la interfaz de red activa (por ejemplo, Ethernet o Wi-Fi).\
2. Iniciá la captura haciendo clic en el botón azul de inicio.\
3. Ejecutá los programas servidor y cliente (TCP o UDP).\
4. Deten la captura una vez finalizada la comunicación.\
5. Usá filtros para visualizar solo el tráfico relevante.
🧩 Filtros Útiles:
tcp.port == 5000→ Muestra solo paquetes TCP del puerto 5000.
udp.port == 5001→ Muestra solo datagramas UDP del puerto 5001.
ip.addr == 127.0.0.1→Muestra tráfico local.
tcp.flags.syn == 1→ Identificación el inicio de una conexión TCP.
tcp.flags.fin == 1→ Identificación de la finalización de una conexión TCP.
📈 Análisis de Resultados:\
Observá el intercambio de paquetes `SYN`, `ACK`, `FIN` en TCP.\
Verificá la ausencia de handshake en UDP.\
Compará los tiempos de envío y recepción.\
Exportá la captura para documentar las pruebas (Archivo → Exportar paquetes).
Wireshark también permite reconstruir fluidos TCP (Seguir → TCP Stream) para analizar el contenido de los
mensajes transmitidos.