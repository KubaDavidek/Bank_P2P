import socket
import threading

from protocol import handle_command
from storage import JsonStorage
from bank_service import BankService
from logger import setup_logger
from ui import start_ui


def get_local_ip() -> str:
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except Exception:
        return "127.0.0.1"
    finally:
        s.close()


def handle_client(client_socket, client_address, bank_ip, bank_service, logger, running_event):
    logger.info(f"CLIENT CONNECT | {client_address}")
    client_socket.settimeout(1.0)
    buffer = ""

    try:
        while running_event.is_set():
            try:
                data = client_socket.recv(1024)
            except socket.timeout:
                continue

            if not data:
                break

            buffer += data.decode("utf-8", errors="replace")

            while "\n" in buffer and running_event.is_set():
                line, buffer = buffer.split("\n", 1)
                line = line.rstrip("\r")
                if line == "":
                    continue

                logger.info(f"RECV | {client_address} | {line}")
                response = handle_command(line, bank_ip, bank_service)

                if response:
                    logger.info(f"SEND | {client_address} | {response.strip()}")
                    client_socket.sendall(response.encode("utf-8"))

        try:
            client_socket.sendall("ER Node je vypnuty\n".encode("utf-8"))
        except Exception:
            pass

    finally:
        try:
            client_socket.close()
        except Exception:
            pass
        logger.info(f"CLIENT DISCONNECT | {client_address}")


def start_server(host: str, port: int, bank_ip: str, bank_service, logger, running_event: threading.Event):
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((host, port))
    server_socket.listen()
    server_socket.settimeout(1.0)

    logger.info(f"SERVER START | host={host} port={port} bank_ip={bank_ip}")

    client_threads: list[threading.Thread] = []

    try:
        while running_event.is_set():
            try:
                client_socket, client_address = server_socket.accept()
            except socket.timeout:
                continue

            logger.info(f"ACCEPT | {client_address}")

            t = threading.Thread(
                target=handle_client,
                args=(client_socket, client_address, bank_ip, bank_service, logger, running_event),
                daemon=True
            )
            t.start()
            client_threads.append(t)

    finally:
        try:
            server_socket.close()
        except Exception:
            pass

        for t in client_threads:
            t.join(timeout=0.2)

        logger.info("SERVER STOPPED")


if __name__ == "__main__":
    HOST = "0.0.0.0"
    PORT = 65530

    BANK_IP = get_local_ip()
    logger = setup_logger()

    storage = JsonStorage("data/accounts.json")
    BANK_SERVICE = BankService(storage)

    running_event = threading.Event()
    running_event.set()

    def shutdown_callback():
        logger.info("UI SHUTDOWN REQUEST")
        running_event.clear()

    server_thread = threading.Thread(
        target=start_server,
        args=(HOST, PORT, BANK_IP, BANK_SERVICE, logger, running_event),
        daemon=True
    )
    server_thread.start()

    start_ui(BANK_IP, PORT, BANK_SERVICE, shutdown_callback)
