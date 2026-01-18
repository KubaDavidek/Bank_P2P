# P2P Bank Node 

Školní projekt – P2P bankovní uzel komunikující pomocí TCP/IP.
Aplikace je ovladatelná textovými příkazy přes PuTTY/telnet.

## Cíl projektu
Vytvořit bankovní node, který podporuje příkazy BC, AC, AD, AW, AB, AR, BA, BN
a v rozšíření ESSENTIALS umožňuje proxy komunikaci mezi bankovními uzly.

## Architektura
Projekt je navržen jako vrstvená architektura:
- Network Layer (TCP server)
- Protocol Layer (parsování a validace příkazů)
- Business Logic Layer (bankovní pravidla)
- Data Layer (persistentní úložiště)
- Cross-cutting (logování, timeouty)

## Stav projektu
Projekt je ve fázi implementace.
Dokumentace a architektonický návrh jsou dokončeny.