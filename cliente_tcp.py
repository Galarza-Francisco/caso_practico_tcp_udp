import socket

# Crear socket TCP (AF_INET = IPv4, SOCK_STREAM = TCP)
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Conectar al servidor (handshake de 3 vías: SYN -> SYN+ACK -> ACK)
print("Conectando al servidor TCP...")
cliente.connect(('localhost', 5000))

# Enviar mensaje al servidor
mensaje = "Hola Servidor, soy el Cliente TCP"
cliente.sendall(mensaje.encode())
print(f"Mensaje enviado: {mensaje}")

# Recibir respuesta del servidor
respuesta = cliente.recv(1024).decode()
print(f"Respuesta del servidor: {respuesta}")

# Cerrar la conexión (terminación en 4 pasos: FIN -> ACK -> FIN -> ACK)
cliente.close()
print("Conexión TCP cerrada")
