import socket
import threading

HOST = '0.0.0.0'
PORT = 12345

def handle_client(conn, addr):
    print(f"[+] Conectado por {addr}")
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            print(f"Cliente: {data.decode()}")
        except ConnectionResetError:
            break
    conn.close()
    print("[-] Cliente desconectado.")

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(1)
print(f"[*] Servidor escuchando en {HOST}:{PORT}")

conn, addr = server_socket.accept()
threading.Thread(target=handle_client, args=(conn, addr)).start()

try:
    while True:
        msg = input()
        conn.sendall(msg.encode())
except KeyboardInterrupt:
    print("\n[!] Cerrando servidor.")
    conn.close()
    server_socket.close()

