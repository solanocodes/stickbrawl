# STICK BRAWL 🥊

A downloadable Python/Pygame platform fighter with online multiplayer.

---

## INSTALL & PLAY (2 steps)

### Step 1 — Install Python
Download Python 3.11+ from https://www.python.org/downloads/
✅ Check "Add Python to PATH" during install

### Step 2 — Run the game

**Windows:** Double-click `client/play.bat`
**Mac/Linux:** Run `chmod +x client/play.sh && ./client/play.sh`

Or manually:
```
pip install pygame websockets
python client/game.py
```

---

## ONLINE MULTIPLAYER SETUP

Online play needs a relay server. You have two options:

### Option A — Free cloud server (recommended, play from anywhere)

1. Create a free account at https://render.com
2. Create a new "Web Service" → connect this repo (or upload the `/server` folder)
3. Set:
   - **Build command:** `pip install -r requirements.txt`
   - **Start command:** `python server.py`
   - **Environment:** Python 3
4. Deploy — you'll get a URL like `stickbrawl-xyz.onrender.com`
5. In the game, set Server URL to: `ws://stickbrawl-xyz.onrender.com`

> 💡 **Railway.app** works the same way and also has a free tier.

### Option B — Local network only

Run the server on one machine:
```
cd server
pip install websockets
python server.py
```

Both players set Server URL to `ws://HOST_IP:8765` (find your IP with `ipconfig` on Windows or `ifconfig` on Mac).

---

## HOW TO PLAY ONLINE

**Host:**
1. Click **HOST** tab → pick your character
2. Set Server URL to your deployed server
3. Click **CREATE ROOM** → you'll see a 4-digit code
4. Share the code + server URL with your opponent

**Guest:**
1. Click **JOIN** tab → pick your character
2. Enter the same Server URL
3. Enter the 4-digit room code → **JOIN & FIGHT**

---

## CONTROLS

| Action     | Player 1     | Player 2     |
|------------|--------------|--------------|
| Move       | WASD         | Arrow Keys   |
| Punch      | E            | 0            |
| Ability 1  | F            | 1            |
| Ability 2  | G            | 2            |
| Ability 3  | H            | 3            |
| Ability 4  | J            | 4            |
| Fullscreen | F11          | F11          |
| Quit/Back  | ESC          | ESC          |

---

## CHARACTERS

| Fighter | Style             | Key Moves                    |
|---------|-------------------|------------------------------|
| PHANTOM | Teleport Assassin | Blink, Phase Dash, Void Burst|
| BLAZE   | Fire Berserker    | Flame Dash, Meteor           |
| VOLT    | Lightning Strike  | Chain Lightning, Overcharge  |
| TITAN   | Heavy Brawler     | Ground Slam, Seismic Crush   |
| SPECTER | Cursed Trickster  | Hex Shot, Nightmare          |

---

## PACKAGE AS STANDALONE EXE (optional)

```
pip install pyinstaller
cd client
pyinstaller --onefile --windowed --name "StickBrawl" game.py
```
The `.exe` (Windows) or binary (Mac/Linux) appears in `dist/`.
