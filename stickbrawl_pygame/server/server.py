"""
STICK BRAWL - Relay Server
Deploy free to Render.com or Railway.app:
  - Render: connect GitHub repo, set start command to: python server.py
  - Railway: connect GitHub repo, auto-detects Python

Or run locally: python server.py
"""
import asyncio
import json
import random
import websockets
from websockets.server import serve

rooms = {}  # code -> {host: ws, guest: ws|None, host_char: int, guest_char: int}

def gen_code():
    while True:
        code = str(random.randint(1000, 9999))
        if code not in rooms:
            return code

async def send(ws, obj):
    try:
        await ws.send(json.dumps(obj))
    except Exception:
        pass

async def handler(ws):
    room_code = None
    role = None

    try:
        async for raw in ws:
            try:
                msg = json.loads(raw)
            except Exception:
                continue

            t = msg.get("type")

            # ── HOST creates a room ──────────────────────────────
            if t == "create":
                code = gen_code()
                rooms[code] = {"host": ws, "guest": None,
                               "host_char": msg.get("char", 0),
                               "guest_char": 0}
                room_code = code
                role = "host"
                await send(ws, {"type": "created", "code": code})
                print(f"[+] Room {code} created")

            # ── GUEST joins a room ───────────────────────────────
            elif t == "join":
                code = msg.get("code", "")
                room = rooms.get(code)
                if not room:
                    await send(ws, {"type": "error", "msg": "Room not found"})
                    continue
                if room["guest"] is not None:
                    await send(ws, {"type": "error", "msg": "Room is full"})
                    continue
                room["guest"] = ws
                room["guest_char"] = msg.get("char", 0)
                room_code = code
                role = "guest"
                start = {"type": "start",
                         "p1": room["host_char"],
                         "p2": room["guest_char"]}
                await send(room["host"], start)
                await send(room["guest"], start)
                print(f"[+] Room {code} started: "
                      f"chars {room['host_char']} vs {room['guest_char']}")

            # ── RELAY game messages between players ──────────────
            elif t in ("input", "state", "event", "ping"):
                if t == "ping":
                    await send(ws, {"type": "pong"})
                    continue
                room = rooms.get(room_code)
                if not room:
                    continue
                target = room["guest"] if role == "host" else room["host"]
                if target:
                    await send(target, msg)

    except websockets.exceptions.ConnectionClosed:
        pass
    finally:
        # Clean up room on disconnect
        if room_code and room_code in rooms:
            room = rooms[room_code]
            other = room["guest"] if role == "host" else room["host"]
            if other:
                await send(other, {"type": "disconnect"})
            del rooms[room_code]
            print(f"[-] Room {room_code} closed")

async def main():
    port = 8765
    print(f"🟢 Stick Brawl relay server on ws://0.0.0.0:{port}")
    async with serve(handler, "0.0.0.0", port):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    asyncio.run(main())
