
import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Bind server to IP and port
server_socket.bind(("127.0.0.1", 5178))

print("UDP Server is waiting for messages...")

# Receive message from client
message, client_address = server_socket.recvfrom(1024)

print("Message from client:", message.decode())

# Send response to client
response = "Message received successfully!"

server_socket.sendto(
    response.encode(),
    client_address
)

print("Response sent to client")

server_socket.close()
