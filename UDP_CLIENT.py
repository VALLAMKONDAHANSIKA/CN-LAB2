
import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Get message from user
message = input("Enter message: ")

# Send message to server
client_socket.sendto(
    message.encode(),
    ("127.0.0.1", 5178)
)

# Receive response from server
response, server_address = client_socket.recvfrom(1024)

print("Server response:", response.decode())

# Close socket
client_socket.close()
