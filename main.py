import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server_socket.bind((HOST, PORT))
server_socket.listen()

print(f"Listening on server {HOST}:{PORT}")

client_socket, client_address = server_socket.accept()
print("Connected by:", client_address)

def receive():
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print("Client disconnected")
                break

            message = data.decode()
            print("Client:", message)

        except:
            break

def send():
    while True:
        msg = input("You: ")
        if msg.lower() == "exit":
            client_socket.close()  
            break

        try:
            client_socket.sendall(msg.encode())
        except:
            break

threading.Thread(target=receive, daemon=True).start()
threading.Thread(target=send).start()
