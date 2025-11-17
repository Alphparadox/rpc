import socket
import os

def get_cpu_load():
    load = os.popen("top -bn1 | grep 'Cpu(s)' | awk '{print 100 - $8}'").read().strip()
    if load == "":
        return "Could not fetch CPU load"
    load = float(load)

    if load > 70:
        state = "Overloaded"
    elif load >= 30:
        state = "Moderately Loaded"
    else:
        state = "Lightly Loaded"

    return f"CPU Load: {load:.2f}% | State: {state}"

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 5000))

print("Connected to Server. Type 'quit' to exit, 'cpu' to check load.")

while True:
    msg = input("Client: ")
    client.send(msg.encode())

    if msg.lower() == "quit":
        break

    reply = client.recv(1024).decode()
    print(f"Server: {reply}")

client.close()
