import socket

# Server configuration
HOST = '127.0.0.1'  # Same as server
PORT = 5000

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

print("Connected to server. Type 'exit' to quit.")

while True:
    # Send message to server
    message = input("You: ")
    client_socket.send(message.encode())
    if message.lower() == 'exit':
        break

    # Receive message from server
    data = client_socket.recv(1024).decode()
    if not data or data.lower() == 'exit':
        print("Server disconnected.")
        break
    print(f"Server: {data}")

client_socket.close()
