def handle_command(line: str, bank_ip: str) -> str:
    cmd = line.strip()
    if cmd == "":
        return ""

    cmd_upper = cmd.upper()

    if cmd_upper == "BC":
        return f"BC {bank_ip}\n"

    return "ER Neznamy prikaz\n"
