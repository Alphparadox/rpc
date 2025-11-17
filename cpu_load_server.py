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


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 5000))
server.listen(1)

print("Server is running... Waiting for client connection...")
conn, addr = server.accept()
print(f"Connected to client at {addr}")

while True:
    data = conn.recv(1024).decode()
    if not data or data.lower() == "quit":
        print("Client disconnected.")
        break
    print(f"Client: {data}")

    if data.lower() == "cpu":
        response = get_cpu_load()
    else:
        response = input("Server: ")

    conn.send(response.encode())

conn.close()
server.close()
