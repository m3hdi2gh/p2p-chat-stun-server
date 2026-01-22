import sys
import time
from peer.app.core.config import settings


def run_cli() -> None:
    print("Peer CLI started")
    print(f"USERNAME={settings.username}")
    print(f"PEER_PORT={settings.peer_port}")
    print(f"STUN_URL={settings.stun_url}")

    # If not running interactively (e.g., docker compose), keep the process alive.
    if not sys.stdin.isatty():
        print("Non-interactive mode detected. Keeping peer running...")
        while True:
            time.sleep(3600)

    print("Type 'quit' to exit.")

    while True:
        try:
            cmd = input("peer> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print("\nBye.")
            break

        if cmd in {"quit", "exit"}:
            print("Bye.")
            break

        if not cmd:
            continue

        print("Unknown command (for now). Try: quit")
