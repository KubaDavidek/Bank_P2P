import socket


def start_server(host: str, port: int):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((host, port))
    server_socket.listen()

    print(f"Server běží na {host}:{port}")

    while True:
        client_socket, client_address = server_socket.accept()
        print(f"Připojen klient: {client_address}")
        client_socket.close()


if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORT = 65530

    start_server(HOST, PORT)
