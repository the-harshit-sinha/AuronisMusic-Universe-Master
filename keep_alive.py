# Auronis Music Universe — Render free-tier keep-alive server
#
# Render's free "Web Service" tier spins the app down after ~15 minutes
# without inbound HTTP traffic. This module:
#   1. Starts a tiny Flask server bound to $PORT so Render treats the
#      bot as a Web Service (required for the free tier).
#   2. Pings that server's own public URL every 60 seconds from a
#      background thread, so Render always sees recent traffic and
#      never spins the service down.
#
# It is safe to import/run this on any platform — on non-Render hosts
# (a VPS, Oracle Cloud, etc.) it just runs a harmless extra web server;
# set KEEP_ALIVE=False in your env if you don't want it at all.

import os
import threading
import time

import requests
from flask import Flask

app = Flask(__name__)

PING_INTERVAL = 60  # seconds


@app.route("/")
def home():
    return "Auronis Music Universe is alive! 🎶"


@app.route("/ping")
def ping():
    return "pong"


def _run_server():
    port = int(os.environ.get("PORT", 8080))
    # use_reloader=False is required — Flask's reloader spawns a second
    # process, which breaks the asyncio bot loop running alongside it.
    app.run(host="0.0.0.0", port=port, use_reloader=False)


def _self_ping_loop():
    # Render sets RENDER_EXTERNAL_URL automatically for Web Services.
    # Falls back to a manually-set KEEP_ALIVE_URL for other hosts.
    base_url = os.environ.get("RENDER_EXTERNAL_URL") or os.environ.get("KEEP_ALIVE_URL")
    port = os.environ.get("PORT", "8080")
    target = f"{base_url}/ping" if base_url else f"http://127.0.0.1:{port}/ping"

    while True:
        time.sleep(PING_INTERVAL)
        try:
            requests.get(target, timeout=10)
        except Exception:
            # Never let a failed ping crash the bot — just try again
            # after the next interval.
            pass


def keep_alive():
    """Call this once at startup to launch the keep-alive web server
    and the 60-second self-ping loop as background daemon threads."""
    threading.Thread(target=_run_server, daemon=True).start()
    threading.Thread(target=_self_ping_loop, daemon=True).start()
