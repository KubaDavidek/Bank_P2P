# Changelog

## 2026-01-26 – Jakub Davídek
- Přidání jednoduchého webového uživatelského rozhraní (Flask) pro monitoring běhu P2P Bank Node.
- UI zobrazuje stav nodu (RUNNING), IP adresu banky, TCP port, počet účtů (BN) a celkový objem peněz v bance (BA).
- Implementováno tlačítko pro bezpečné vypnutí nodu z UI.
- Propojení UI s běžícím TCP serverem pomocí vláken (threading).
- Rozšíření logování o události související s UI (spuštění, požadavek na vypnutí).
