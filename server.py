import socket
import threading

HOST = "0.0.0.0"
PORT = 5555

clients = []


def handle_client(conn: socket.socket):
    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            for client in clients:
                if client != conn:
                    client.sendall(data)
        except Exception:
            break

    clients.remove(conn)
    conn.close()


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind((HOST, PORT))
server.listen()
print(f"Сервер LogiTalk запущено на порту {PORT}...")

while True:
    conn, addr = server.accept()
    print(f"Підключився: {addr}")
    clients.append(conn)
    threading.Thread(target=handle_client, args=(conn,), daemon=True).start()
