import socket
from datetime import datetime

HOST = "0.0.0.0"
PORT = 8080

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen(5)

print("Honeypot server started...")
print("Listening for connections...")

while True:
    client_socket, addr = server.accept()

    attacker_ip = addr[0]
    attacker_port = addr[1]

    print(f"[ALERT] Connection attempt from {attacker_ip}:{attacker_port}")

    log = open("honeypot_log.txt", "a")
    log.write(f"{datetime.now()} - Connection attempt from {attacker_ip}:{attacker_port}\n")
    log.close()

    message = "Unauthorized access detected!\n"
    client_socket.send(message.encode())

    client_socket.close()
