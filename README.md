# P2P Bank Node

Školní projekt – P2P bankovní uzel (node) komunikující pomocí TCP/IP.
Aplikace simuluje banku, ve které lze zakládat bankovní účty, vkládat
a vybírat peníze a zjišťovat zůstatky.

Aplikace je ovladatelná textovými příkazy zasílanými ručně pomocí
PuTTY nebo telnetu.

---

## Cíl projektu

Cílem projektu je vytvořit bankovní uzel dle architektury P2P
(peer-to-peer), který:

- komunikuje přes TCP/IP
- naslouchá na zvoleném portu (65525–65535)
- podporuje přesně dané textové příkazy
- umožňuje výměnu informací mezi bankami (ESSENTIALS – proxy)
- ukládá data persistentně, aby se po restartu neztratila

---

## Použité technologie

- Python 3
- TCP/IP sockety
- Textový protokol (UTF-8)
- JSON soubor jako persistentní úložiště
- PuTTY / telnet jako klient

---

## Architektura

Projekt je navržen jako vrstvená architektura:

- TCP server – přijímá připojení klientů
- Protocol – parsuje a validuje příkazy
- BankService – obsahuje bankovní logiku
- Storage – zajišťuje uložení dat do JSON
- Proxy – přeposílá příkazy na jiné bankovní uzly

---

## Struktura projektu

src/
- server.py – TCP server
- protocol.py – zpracování příkazů
- proxy.py – proxy komunikace
- bank_service.py – bankovní logika
- storage.py – persistentní ukládání

data/
- persistentní data (ignorováno v gitu)

docs/
- textová analýza
- architektonický diagram

---

## Spuštění aplikace

### Požadavky
- Python 3.x
- PuTTY (nebo telnet)

### Spuštění serveru
V kořenové složce projektu spusť:

py src/server.py

Server začne naslouchat na výchozím portu (např. 65530).

Pro testování více bank na jednom počítači lze server spustit s parametry:

py src/server.py 127.0.0.1 65530
py src/server.py 127.0.0.2 65530

---

## Připojení pomocí PuTTY

1. Otevři PuTTY
2. Host Name: IP adresa serveru (např. 127.0.0.1)
3. Port: 65530
4. Connection type: Telnet (nebo Raw)
5. Připoj se a zadávej příkazy

---

## Podporované příkazy

- BC – vrátí kód banky (IP adresu)
- AC – vytvoří nový účet
- AB <account>/<ip> – vrátí zůstatek účtu
- AD <account>/<ip> <částka> – vložení peněz
- AW <account>/<ip> <částka> – výběr peněz
- AR <account>/<ip> – smazání účtu (jen při zůstatku 0)
- BA – celková částka v bance
- BN – počet klientů v bance

---

## ESSENTIALS – Proxy komunikace

Pokud příkazy AB, AD nebo AW obsahují IP adresu jiné banky,
aplikace se chová jako proxy:

- připojí se na cílový bankovní uzel
- přepošle příkaz
- vrátí odpověď původnímu klientovi

---

## Persistence dat

- Stav účtů a zůstatků je ukládán do JSON souboru
- Data zůstávají zachována i po restartu aplikace
- Datové soubory jsou ignorovány pomocí .gitignore

---


