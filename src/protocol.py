def handle_command(line: str, bank_ip: str, bank_service) -> str:
    cmd = line.strip()
    if cmd == "":
        return ""

    cmd_upper = cmd.upper()

    if cmd_upper == "BC":
        return f"BC {bank_ip}\n"

    if cmd_upper == "AC":
        acc = bank_service.create_account()
        return f"AC {acc}/{bank_ip}\n"

    return "ER Neznamy prikaz\n"
