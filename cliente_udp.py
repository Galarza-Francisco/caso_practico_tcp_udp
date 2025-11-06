import socket

# Crear socket UDP (AF_INET = IPv4, SOCK_DGRAM = UDP)
cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Enviar datagrama al servidor (sin conexión previa)
mensaje = "Hola Servidor, soy el Cliente UDP"
cliente.sendto(mensaje.encode(), ('localhost', 5001))
print(f"Mensaje enviado: {mensaje}")

# Recibir respuesta del servidor
datos, _ = cliente.recvfrom(1024)
print(f"Respuesta del servidor: {datos.decode()}")

# Cerrar el socket del cliente
cliente.close()
print("Cliente UDP finalizado")
