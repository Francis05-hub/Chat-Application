import socket

# Server configuration
HOST = '127.0.0.1'  # Localhost
PORT = 5000

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)

print(f"Server started on {HOST}:{PORT}")
print("Waiting for connection...")

# Accept connection
conn, addr = server_socket.accept()
print(f"Connected by {addr}")

while True:
    # Receive message from client
    data = conn.recv(1024).decode()
    if not data or data.lower() == 'exit':
        print("Client disconnected.")
        break
    print(f"Client: {data}")

    # Send message to client
    message = input("You: ")
    conn.send(message.encode())
    if message.lower() == 'exit':
        break

conn.close()
server_socket.close()
