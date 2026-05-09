import socket
import threading

HOST = '127.0.0.1'  # Cambia a la IP del servidor si es necesario
PORT = 12345

def receive_messages(sock):
    while True:
        try:
            data = sock.recv(1024)
            if not data:
                break
            print(f"Servidor: {data.decode()}")
        except ConnectionResetError:
            break

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))
print(f"[+] Conectado a {HOST}:{PORT}")

threading.Thread(target=receive_messages, args=(client_socket,), daemon=True).start()

try:
    while True:
        msg = input()
        client_socket.sendall(msg.encode())
except KeyboardInterrupt:
    print("\n[!] Cerrando cliente.")
    client_socket.close()

