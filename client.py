import socket
import threading

HOST = "127.0.0.1"
PORT = 5000

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

def receive():
    while True:
        try:
            data = client_socket.recv(1024)
            if not data:
                print("Server disconnected")
                break

            msg = data.decode()
            print("Server:", msg)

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

# Start threads
threading.Thread(target=receive, daemon=True).start()
threading.Thread(target=send).start()

