import socket

# Crear socket TCP (AF_INET = IPv4, SOCK_STREAM = TCP)
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Vincular el socket al host y puerto
servidor.bind(('localhost', 5000))

# Escuchar conexiones entrantes (máximo 1 en cola)
servidor.listen(1)
print("Servidor TCP esperando conexión en puerto 5000...")

# Aceptar la conexión del cliente
# conn = objeto de conexión, addr = dirección del cliente
conn, addr = servidor.accept()

print(f"Conectado con {addr}")

# Recibir datos del cliente (máximo 1024 bytes)
datos = conn.recv(1024).decode()
print(f"Mensaje recibido: {datos}")

# Enviar respuesta al cliente
conn.sendall("Mensaje recibido correctamente".encode())

# Cerrar la conexión con el cliente
conn.close()

# Cerrar el socket del servidor
servidor.close()
print("Conexión TCP finalizada")
