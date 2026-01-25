from proxy import forward_command

DEFAULT_PEER_PORT = 65530


def handle_command(line: str, bank_ip: str, bank_service) -> str:
    cmd = line.strip()
    if cmd == "":
        return ""

    parts = cmd.split()
    code = parts[0].upper()


    if code == "BC":
        return f"BC {bank_ip}\n"

    if code == "AC":
        acc = bank_service.create_account()
        return f"AC {acc}/{bank_ip}\n"

    if code == "AB":
        if len(parts) != 2:
            return "ER Spatny format prikazu AB\n"

        try:
            account, ip = parse_account_ip(parts[1])
        except ValueError as e:
            return f"ER {e}\n"

        if ip != bank_ip:
            try:
                return forward_command(ip, DEFAULT_PEER_PORT, cmd)
            except Exception:
                return "ER Proxy chyba (timeout nebo nelze pripojit)\n"

        try:
            bal = bank_service.get_balance(account)
            return f"AB {bal}\n"
        except ValueError:
            return "ER Ucet neexistuje\n"

    if code == "AD":
        if len(parts) != 3:
            return "ER Spatny format prikazu AD\n"

        try:
            account, ip = parse_account_ip(parts[1])
        except ValueError as e:
            return f"ER {e}\n"


        if not parts[2].isdigit():
            return "ER Spatny format castky\n"
        amount = int(parts[2])

        if ip != bank_ip:
            try:
                return forward_command(ip, DEFAULT_PEER_PORT, cmd)
            except Exception:
                return "ER Proxy chyba (timeout nebo nelze pripojit)\n"

        try:
            bank_service.deposit(account, amount)
            return "AD\n"
        except ValueError as e:
            return f"ER {e}\n"

    if code == "AW":
        if len(parts) != 3:
            return "ER Spatny format prikazu AW\n"

        try:
            account, ip = parse_account_ip(parts[1])
        except ValueError as e:
            return f"ER {e}\n"

        if not parts[2].isdigit():
            return "ER Spatny format castky\n"
        amount = int(parts[2])

        if ip != bank_ip:
            try:
                return forward_command(ip, DEFAULT_PEER_PORT, cmd)
            except Exception:
                return "ER Proxy chyba (timeout nebo nelze pripojit)\n"

        try:
            bank_service.withdraw(account, amount)
            return "AW\n"
        except ValueError as e:
            return f"ER {e}\n"

    if code == "AR":
        if len(parts) != 2:
            return "ER Spatny format prikazu AR\n"

        try:
            account, ip = parse_account_ip(parts[1])
        except ValueError as e:
            return f"ER {e}\n"

        if ip != bank_ip:
            return "ER Cizi banka (proxy bude doplnena pozdeji)\n"

        try:
            bank_service.remove_account(account)
            return "AR\n"
        except ValueError as e:
            return f"ER {e}\n"

    if code == "BA":
        if len(parts) != 1:
            return "ER Spatny format prikazu BA\n"
        total = bank_service.total_amount()
        return f"BA {total}\n"

    if code == "BN":
        if len(parts) != 1:
            return "ER Spatny format prikazu BN\n"
        count = bank_service.number_of_clients()
        return f"BN {count}\n"

    return "ER Neznamy prikaz\n"


def parse_account_ip(token: str):
    if "/" not in token:
        raise ValueError("Spatny format uctu")
    acc_str, ip = token.split("/", 1)
    if not acc_str.isdigit():
        raise ValueError("Spatny format uctu")
    acc = int(acc_str)
    if acc < 10000 or acc > 99999:
        raise ValueError("Cislo uctu mimo rozsah")
    return acc, ip

