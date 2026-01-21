import socket

import socket

def handle_client(client_socket: socket.socket, client_address):
    print(f"Připojen klient: {client_address}")
    client_socket.settimeout(60)

    buffer = ""

    try:
        client_socket.sendall("Vitej\n".encode("utf-8"))

        while True:
            data = client_socket.recv(1024)
            if not data:
                break

            buffer += data.decode("utf-8", errors="replace")

            while "\n" in buffer:
                line, buffer = buffer.split("\n", 1)
                line = line.rstrip("\r")

                if line == "":
                    continue

                print(f"Prijato: {line}")
                cmd = line.strip()
                cmd_upper = cmd.upper()

                if cmd_upper == "BC":
                    response = f"BC {HOST}\n"
                else:
                    response = "ER Neznamy prikaz\n"

                client_socket.sendall(response.encode("utf-8"))


    except socket.timeout:
        client_socket.sendall("ER Client timeout\n".encode("utf-8"))
    except Exception as e:
        try:
            client_socket.sendall(f"ER Chyba serveru: {e}\n".encode("utf-8"))
        except Exception:
            pass
    finally:
        client_socket.close()
        print(f"Odpojen klient: {client_address}")

def start_server(host: str, port: int):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    server_socket.bind((host, port))
    server_socket.listen()

    print(f"Server běží na {host}:{port}")

    while True:
        client_socket, client_address = server_socket.accept()
        handle_client(client_socket, client_address)



if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORT = 65530

    start_server(HOST, PORT)
