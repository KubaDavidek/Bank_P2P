import socket
from protocol import handle_command
from storage import JsonStorage
from bank_service import BankService
from logger import setup_logger


def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


def handle_client(client_socket: socket.socket, client_address, bank_ip: str, bank_service, logger):
    logger.info(f"CLIENT CONNECT | {client_address}")
    client_socket.settimeout(60)
    buffer = ""

    try:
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

                logger.info(f"RECV | {client_address} | {line}")
                response = handle_command(line, bank_ip, bank_service)

                if response:
                    logger.info(f"SEND | {client_address} | {response.strip()}")
                    client_socket.sendall(response.encode("utf-8"))

    except socket.timeout:
        logger.warning(f"TIMEOUT | {client_address}")
        try:
            client_socket.sendall("ER Client timeout\n".encode("utf-8"))
        except Exception:
            pass
    except Exception as e:
        logger.exception(f"SERVER ERROR | {client_address} | {e}")
        try:
            client_socket.sendall("ER Chyba serveru\n".encode("utf-8"))
        except Exception:
            pass
    finally:
        client_socket.close()
        logger.info(f"CLIENT DISCONNECT | {client_address}")


def start_server(host: str, port: int, bank_ip: str, bank_service, logger):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen()

    logger.info(f"SERVER START | host={host} port={port} bank_ip={bank_ip}")

    while True:
        client_socket, client_address = server_socket.accept()
        logger.info(f"ACCEPT | {client_address}")
        handle_client(client_socket, client_address, bank_ip, bank_service, logger)


if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORT = 65530

    BANK_IP = get_local_ip()
    logger = setup_logger()

    storage = JsonStorage("data/accounts.json")
    BANK_SERVICE = BankService(storage)

    start_server(HOST, PORT, BANK_IP, BANK_SERVICE, logger)
