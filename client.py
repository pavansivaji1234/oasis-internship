import socket
import threading

# Server connection
host = '127.0.0.1'
port = 12346

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((host, port))

# Input your name
username = input("Enter your name: ")

# Receive messages from server
def receive():
    while True:
        try:
            message = client.recv(1024).decode('utf-8')
            if message == 'NAME':
                client.send(username.encode('utf-8'))
            else:
                print(message)
        except:
            print("An error occurred!")
            client.close()
            break

# Send messages to server
def write():
    while True:
        message = f"{username}: {input('')}"
        client.send(message.encode('utf-8'))

# Start threads
receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(target=write)
write_thread.start()