import socket

def forward_command(ip: str, port: int, command: str, timeout: float = 5.0) -> str:

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(timeout)
    try:
        s.connect((ip, port))
        s.sendall((command.strip() + "\n").encode("utf-8"))

        data = b""
        while b"\n" not in data:
            chunk = s.recv(1024)
            if not chunk:
                break
            data += chunk

        resp = data.decode("utf-8", errors="replace")
        line = resp.split("\n", 1)[0].rstrip("\r")
        return line + "\n"
    finally:
        s.close()
