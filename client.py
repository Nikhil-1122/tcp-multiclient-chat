import socket
import threading

HOST = input("Enter server IP: ")
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

def receive_messages():
    while True:
        try:
            message = client.recv(1024).decode()
            print("\n" + message)
        except:
            print("Connection closed")
            client.close()
            break

def send_messages():
    while True:
        msg = input()
        client.send(msg.encode())

threading.Thread(target=receive_messages).start()
threading.Thread(target=send_messages).start()