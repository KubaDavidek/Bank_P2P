from flask import Flask, request, redirect, url_for, render_template_string
import threading
import time

def start_ui(bank_ip: str, port: int, bank_service, shutdown_callback):
    app = Flask(__name__)

    TEMPLATE = """
    <!doctype html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>P2P Bank Node - Monitoring</title>
        <style>
            body { font-family: Arial, sans-serif; margin: 30px; }
            .card { border: 1px solid #ccc; border-radius: 10px; padding: 16px; max-width: 520px; }
            .row { margin: 6px 0; }
            .label { font-weight: bold; display:inline-block; width: 160px; }
            .ok { color: #1a7f37; font-weight: bold; }
            .btn { padding: 10px 14px; border: 0; border-radius: 8px; cursor: pointer; }
            .danger { background: #d1242f; color: white; }
            .muted { color: #666; font-size: 12px; margin-top: 10px; }
        </style>
    </head>
    <body>
        <h2>P2P Bank Node – Monitoring</h2>

        <div class="card">
            <div class="row"><span class="label">Stav:</span> <span class="ok">RUNNING</span></div>
            <div class="row"><span class="label">Bank IP (kód):</span> {{ bank_ip }}</div>
            <div class="row"><span class="label">TCP Port:</span> {{ port }}</div>
            <div class="row"><span class="label">Počet účtů (BN):</span> {{ clients }}</div>
            <div class="row"><span class="label">Celkem peněz (BA):</span> {{ total }}</div>

            <form method="post" action="/shutdown" style="margin-top: 14px;">
                <button class="btn danger" type="submit">Bezpečně vypnout node</button>
            </form>

            <div class="muted">
                UI je pouze pro monitoring. Bankovní příkazy zadávej přes PuTTY/telnet.
            </div>
        </div>
    </body>
    </html>
    """

    @app.get("/")
    def index():
        try:
            clients = bank_service.number_of_clients()
            total = bank_service.total_amount()
        except Exception:
            clients = "?"
            total = "?"
        return render_template_string(TEMPLATE, bank_ip=bank_ip, port=port, clients=clients, total=total)

    @app.post("/shutdown")
    def shutdown():
        threading.Thread(target=shutdown_callback, daemon=True).start()
        time.sleep(0.2)
        return redirect(url_for("index"))

    app.run(host="127.0.0.1", port=8000, debug=False, use_reloader=False)
