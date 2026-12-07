"""Minimal starter bot for TwoSheep.io (a free online alternative to Catan).

Run with the @2sheep/mcp bot runner:
    npx -y @2sheep/mcp@latest bot --key-file my-bot.key --host -- python3 examples/random_bot.py

Full protocol & OpenHex REST docs: https://twosheep.io/help/bots
"""

import json
import random
import sys


def main() -> None:
    for line in sys.stdin:
        message = json.loads(line)
        msg_type = message.get("type")

        if msg_type == "act":
            if message.get("reason") == "trade_offer":
                answer = {"id": message["id"], "pass": True}
            else:
                legal = message["legalActions"]
                answer = {"id": message["id"], "index": random.randrange(len(legal))}
            print(json.dumps(answer), flush=True)
        elif msg_type == "bye":
            break


if __name__ == "__main__":
    main()
