import socket

# Crear socket UDP (AF_INET = IPv4, SOCK_DGRAM = UDP)
servidor = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Vincular el socket al host y puerto
servidor.bind(('localhost', 5001))
print("Servidor UDP esperando mensajes en puerto 5001...")

# Recibir datagrama del cliente (no hay handshake previo)
# datos = mensaje recibido, addr = dirección del cliente
datos, addr = servidor.recvfrom(1024)
print(f"Mensaje recibido de {addr}: {datos.decode()}")

# Enviar respuesta al cliente
servidor.sendto("Mensaje recibido (UDP)".encode(), addr)
print(f"Respuesta enviada a {addr}")

# Cerrar el socket del servidor
servidor.close()
print("Servidor UDP finalizado")
