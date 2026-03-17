
# ═══════════════════════════════════════════════════════
#  AUTO-UPDATER
# ═══════════════════════════════════════════════════════
def check_for_update():
    """Run in background thread. Sets UPDATE_STATE and UPDATE_INFO."""
    global UPDATE_STATE, UPDATE_INFO
    UPDATE_STATE = "checking"
    try:
        url = f"https://api.github.com/repos/{GITHUB_REPO}/releases/latest"
        req = urllib.request.Request(url, headers={"User-Agent": "StickBrawl-Updater"})
        with urllib.request.urlopen(req, timeout=5) as resp:
            data = json.loads(resp.read())

        latest_ver = data.get("tag_name", "").lstrip("v")
        if not latest_ver:
            UPDATE_STATE = "error"
            return

        # Find Windows exe asset
        exe_url = None
        for asset in data.get("assets", []):
            if asset["name"].lower().endswith(".exe"):
                exe_url = asset["browser_download_url"]
                break

        if _version_newer(latest_ver, GAME_VERSION) and exe_url:
            UPDATE_STATE = "available"
            UPDATE_INFO["version"]  = latest_ver
            UPDATE_INFO["exe_url"]  = exe_url
            UPDATE_INFO["notes"]    = data.get("body", "")[:200]
        else:
            UPDATE_STATE = "uptodate"

    except Exception as e:
        UPDATE_STATE = "error"
        UPDATE_INFO["error"] = str(e)


def _version_newer(a, b):
    """Return True if version string a > b."""
    try:
        def parts(v): return [int(x) for x in v.split(".")]
        return parts(a) > parts(b)
    except Exception:
        return False


def download_and_install_update():
    """Download new exe, replace current exe, relaunch."""
    global UPDATE_STATE
    UPDATE_STATE = "downloading"
    try:
        exe_url  = UPDATE_INFO["exe_url"]
        # Figure out where we are
        if getattr(sys, "frozen", False):
            current_exe = sys.executable        # running as PyInstaller bundle
        else:
            UPDATE_STATE = "error"
            UPDATE_INFO["error"] = "Auto-update only works in the built .exe"
            return

        tmp_dir  = tempfile.mkdtemp()
        tmp_exe  = os.path.join(tmp_dir, "StickBrawl_new.exe")

        # Download
        req = urllib.request.Request(exe_url, headers={"User-Agent": "StickBrawl-Updater"})
        with urllib.request.urlopen(req, timeout=60) as resp, open(tmp_exe, "wb") as f:
            shutil.copyfileobj(resp, f)

        # Write a small bat that waits for us to exit, then replaces exe and relaunches
        bat_path = os.path.join(tmp_dir, "update.bat")
        with open(bat_path, "w") as f:
            f.write(f"""@echo off
ping 127.0.0.1 -n 3 >nul
copy /y "{tmp_exe}" "{current_exe}"
start "" "{current_exe}"
del "%~f0"
""")
        subprocess.Popen(["cmd", "/c", bat_path], creationflags=0x08000000)
        pygame.quit()
        sys.exit(0)

    except Exception as e:
        UPDATE_STATE = "error"
        UPDATE_INFO["error"] = f"Download failed: {e}"


def start_update_check():
    global _update_thread
    if GITHUB_REPO == "YOUR_USERNAME/YOUR_REPO":
        return   # not configured yet
    _update_thread = threading.Thread(target=check_for_update, daemon=True)
    _update_thread.start()


# ═══════════════════════════════════════════════════════
#  UPDATE SCREEN (shown on launch if update available)
# ═══════════════════════════════════════════════════════
class UpdateScreen:
    def __init__(self):
        self.downloading = False
        self.blink       = 0.0

    def update(self, dt):
        self.blink += dt

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "skip"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self._click(*event.pos)
        return None

    def _click(self, mx, my):
        sy = SCREEN_H / 720
        cx = SCREEN_W // 2
        update_btn = pygame.Rect(cx - int(150*sy), int(460*sy), int(300*sy), int(52*sy))
        skip_btn   = pygame.Rect(cx - int(150*sy), int(526*sy), int(300*sy), int(44*sy))
        if update_btn.collidepoint(mx, my) and not self.downloading:
            self.downloading = True
            t = threading.Thread(target=download_and_install_update, daemon=True)
            t.start()
            return None
        if skip_btn.collidepoint(mx, my):
            return "skip"
        return None

    def draw(self, surf):
        surf.fill(BG_COL)
        sy = SCREEN_H / 720
        cx = SCREEN_W // 2

        # Header
        draw_text(surf, "UPDATE AVAILABLE", FONT_TITLE, ACCENT2,
                  cx, int(80*sy), "midtop")

        # Version info
        draw_text(surf, f"v{GAME_VERSION}  →  v{UPDATE_INFO.get('version','?')}",
                  FONT_BIG, WHITE, cx, int(165*sy), "midtop")

        # Patch notes box
        notes = UPDATE_INFO.get("notes", "").strip()
        if notes:
            box = pygame.Rect(cx - int(300*sy), int(215*sy), int(600*sy), int(210*sy))
            pygame.draw.rect(surf, PANEL, box, border_radius=8)
            pygame.draw.rect(surf, (40,40,60), box, 1, border_radius=8)
            draw_text(surf, "WHAT'S NEW", FONT_SMALL, DIM,
                      box.x + int(14*sy), box.y + int(12*sy))
            # Word-wrap notes
            words  = notes.split()
            line   = ""
            lines  = []
            max_w  = int(570*sy)
            for w in words:
                test = line + (" " if line else "") + w
                if FONT_TINY.size(test)[0] > max_w:
                    if line: lines.append(line)
                    line = w
                else:
                    line = test
            if line: lines.append(line)
            for li, ln in enumerate(lines[:7]):
                draw_text(surf, ln, FONT_TINY, (180,180,200),
                          box.x + int(14*sy), box.y + int(36*sy) + li*int(22*sy))

        if UPDATE_STATE == "downloading" or self.downloading:
            # Animated dots
            dots = "." * (int(self.blink * 3) % 4)
            draw_text(surf, f"Downloading{dots}", FONT_BIG, ACCENT2,
                      cx, int(460*sy), "midtop")
            draw_text(surf, "Do not close the game", FONT_SMALL, DIM,
                      cx, int(510*sy), "midtop")
        elif UPDATE_STATE == "error":
            draw_text(surf, UPDATE_INFO.get("error","Download failed"),
                      FONT_SMALL, ACCENT, cx, int(460*sy), "midtop")
            skip_btn = pygame.Rect(cx - int(150*sy), int(510*sy), int(300*sy), int(44*sy))
            draw_button(surf, "BACK TO MENU", skip_btn, (60,60,90))
        else:
            update_btn = pygame.Rect(cx - int(150*sy), int(460*sy), int(300*sy), int(52*sy))
            skip_btn   = pygame.Rect(cx - int(150*sy), int(526*sy), int(300*sy), int(44*sy))
            draw_button(surf, "⬇  UPDATE NOW", update_btn, ACCENT2)
            draw_button(surf, "SKIP THIS UPDATE", skip_btn, (60,60,90))

        draw_text(surf, "ESC — Skip", FONT_TINY, DIM, cx, int(590*sy), "midtop")

"""
STICK BRAWL - Pygame Desktop Client
Install: pip install pygame websockets
Run:     python game.py

Controls:
  P1: WASD + FGHJ (abilities) + E (punch)
  P2: Arrow keys + 1234 (abilities) + 0 (punch)

Online: Both players need the server URL and a room code.
"""

import pygame
import sys
import math
import random
import asyncio
import threading
import json
import time
import queue

# ─────────────────────────────────────────────
#  Try to import websockets (optional for local)
# ─────────────────────────────────────────────
try:
    import websockets
    HAS_WS = True
except ImportError:
    HAS_WS = False

import urllib.request
import urllib.error
import subprocess
import os
import tempfile
import shutil

# ─────────────────────────────────────────────
#  VERSION & AUTO-UPDATER CONFIG
#  ↓↓ Change these two lines to match your repo ↓↓
# ─────────────────────────────────────────────
GAME_VERSION   = "1.0.0"
GITHUB_REPO    = "solanocodes/stickbrawl"   # e.g. "seanm/stickbrawl"
# ─────────────────────────────────────────────

UPDATE_STATE   = "idle"    # idle | checking | available | downloading | uptodate | error
UPDATE_INFO    = {}        # filled in when update found
_update_thread = None

pygame.init()
pygame.font.init()
pygame.mixer.init()

# ═══════════════════════════════════════════════════════
#  CONSTANTS
# ═══════════════════════════════════════════════════════
# Resolution set at startup based on display
SCREEN_W, SCREEN_H = 1920, 1080  # default; overridden in main()
FPS = 60
STAGE_PAD = 100

# Colors
BLACK    = (0, 0, 0)
WHITE    = (255, 255, 255)
BG_COL   = (10, 10, 15)
PANEL    = (18, 18, 26)
DIM      = (80, 80, 100)
ACCENT   = (255, 68, 68)
ACCENT2  = (68, 170, 255)

# Physics
GRAVITY    = 0.65
FLOOR_FRIC = 0.80
AIR_FRIC   = 0.90
MAX_FALL   = 20.0
JUMP_HOLD  = 0.75   # reduce gravity while holding jump

# ═══════════════════════════════════════════════════════
#  FONTS — clean readable fonts, sized for 1080p
# ═══════════════════════════════════════════════════════
def load_font(size, bold=False):
    # Prefer clean modern fonts over Impact/bold heavyweights
    candidates = (["Segoe UI", "Calibri", "Verdana", "Tahoma", "Arial"] if not bold
                  else ["Segoe UI Semibold", "Segoe UI Bold", "Verdana", "Arial Bold", "Tahoma"])
    for name in candidates:
        try:
            f = pygame.font.SysFont(name, size, bold=bold)
            if f:
                return f
        except Exception:
            pass
    return pygame.font.Font(None, size)

# Scaled for 1080p — will be reinitialised after we know screen size
FONT_HUGE   = None
FONT_TITLE  = None
FONT_BIG    = None
FONT_MED    = None
FONT_SMALL  = None
FONT_TINY   = None

def init_fonts(scale=1.0):
    global FONT_HUGE, FONT_TITLE, FONT_BIG, FONT_MED, FONT_SMALL, FONT_TINY
    FONT_HUGE   = load_font(int(72  * scale), bold=True)
    FONT_TITLE  = load_font(int(52  * scale), bold=True)
    FONT_BIG    = load_font(int(30  * scale), bold=True)
    FONT_MED    = load_font(int(20  * scale), bold=False)
    FONT_SMALL  = load_font(int(15  * scale), bold=False)
    FONT_TINY   = load_font(int(12  * scale), bold=False)

# ═══════════════════════════════════════════════════════
#  CHARACTER DEFINITIONS
# ═══════════════════════════════════════════════════════
CHARACTERS = [
    {
        "id": "phantom",
        "name": "PHANTOM",
        "tag": "Teleport Assassin",
        "color": (68, 170, 255),
        "abilities": [
            {"name": "Blink",        "key": "F", "cd": 3.0},
            {"name": "Shadow Slash", "key": "G", "cd": 5.0},
            {"name": "Phase Dash",   "key": "H", "cd": 4.0},
            {"name": "Void Burst",   "key": "J", "cd": 7.0},
        ],
        "speed": 5.5, "weight": 0.9, "jump": 15,
    },
    {
        "id": "blaze",
        "name": "BLAZE",
        "tag": "Fire Berserker",
        "color": (255, 110, 0),
        "abilities": [
            {"name": "Flame Dash",  "key": "F", "cd": 3.5},
            {"name": "Fire Wave",   "key": "G", "cd": 5.0},
            {"name": "Combustion",  "key": "H", "cd": 6.0},
            {"name": "Meteor",      "key": "J", "cd": 8.0},
        ],
        "speed": 4.5, "weight": 1.1, "jump": 13,
    },
    {
        "id": "volt",
        "name": "VOLT",
        "tag": "Lightning Strike",
        "color": (255, 238, 0),
        "abilities": [
            {"name": "Thunder Jab",    "key": "F", "cd": 1.5},
            {"name": "Chain Lightning","key": "G", "cd": 4.0},
            {"name": "Static Field",   "key": "H", "cd": 5.5},
            {"name": "Overcharge",     "key": "J", "cd": 9.0},
        ],
        "speed": 6.5, "weight": 0.85, "jump": 14,
    },
    {
        "id": "titan",
        "name": "TITAN",
        "tag": "Heavy Brawler",
        "color": (170, 170, 170),
        "abilities": [
            {"name": "Ground Slam",   "key": "F", "cd": 3.0},
            {"name": "Boulder Throw", "key": "G", "cd": 5.0},
            {"name": "Iron Wall",     "key": "H", "cd": 6.0},
            {"name": "Seismic Crush", "key": "J", "cd": 10.0},
        ],
        "speed": 3.0, "weight": 1.4, "jump": 11,
    },
    {
        "id": "specter",
        "name": "SPECTER",
        "tag": "Cursed Trickster",
        "color": (200, 68, 255),
        "abilities": [
            {"name": "Hex Shot",    "key": "F", "cd": 2.0},
            {"name": "Mirror Twin", "key": "G", "cd": 6.0},
            {"name": "Soul Drain",  "key": "H", "cd": 7.0},
            {"name": "Nightmare",   "key": "J", "cd": 9.0},
        ],
        "speed": 5.0, "weight": 0.95, "jump": 16,
    },
]

# Default server — replace with your deployed server URL
DEFAULT_SERVER = "ws://localhost:8765"

# Available resolutions
RESOLUTIONS = [
    (1920, 1080, "1920 x 1080"),
    (1600,  900, "1600 x 900"),
    (1366,  768, "1366 x 768"),
    (1280,  720, "1280 x 720"),
    (1024,  576, "1024 x 576"),
]
CURRENT_RES_IDX = 2   # default to 1366x768 as safe middle ground
FULLSCREEN = False

# ═══════════════════════════════════════════════════════
#  NETWORKING THREAD
# ═══════════════════════════════════════════════════════
class NetClient:
    """Runs asyncio websocket in a background thread."""
    def __init__(self):
        self.ws = None
        self.loop = None
        self.thread = None
        self.connected = False
        self.recv_q = queue.Queue()   # messages FROM server
        self.send_q = queue.Queue()   # messages TO   server

    def start(self, url):
        self.loop = asyncio.new_event_loop()
        self.thread = threading.Thread(target=self._run, args=(url,), daemon=True)
        self.thread.start()

    def _run(self, url):
        self.loop.run_until_complete(self._connect(url))

    async def _connect(self, url):
        try:
            async with websockets.connect(url, ping_interval=5, ping_timeout=10) as ws:
                self.ws = ws
                self.connected = True
                self.recv_q.put({"type": "_connected"})
                # Pump outgoing + incoming concurrently
                await asyncio.gather(self._sender(), self._receiver())
        except Exception as e:
            self.connected = False
            self.recv_q.put({"type": "_error", "msg": str(e)})

    async def _sender(self):
        while True:
            try:
                obj = self.send_q.get_nowait()
                await self.ws.send(json.dumps(obj))
            except queue.Empty:
                await asyncio.sleep(0.01)
            except Exception:
                break

    async def _receiver(self):
        try:
            async for raw in self.ws:
                self.recv_q.put(json.loads(raw))
        except Exception:
            self.connected = False
            self.recv_q.put({"type": "disconnect"})

    def send(self, obj):
        self.send_q.put(obj)

    def poll(self):
        """Return list of pending messages."""
        msgs = []
        while not self.recv_q.empty():
            msgs.append(self.recv_q.get_nowait())
        return msgs

    def close(self):
        self.connected = False
        if self.ws and self.loop:
            asyncio.run_coroutine_threadsafe(self.ws.close(), self.loop)

# ═══════════════════════════════════════════════════════
#  PARTICLES
# ═══════════════════════════════════════════════════════
class Particle:
    def __init__(self, x, y, color, vx=None, vy=None, life=None, r=3):
        self.x = x
        self.y = y
        angle = random.uniform(0, math.tau) if vx is None else 0
        speed = random.uniform(1, 5) if vx is None else 0
        self.vx = math.cos(angle) * speed if vx is None else vx
        self.vy = (math.sin(angle) * speed - 2) if vy is None else vy
        self.life = life or random.uniform(0.4, 0.9)
        self.max_life = self.life
        self.r = r
        self.color = color

    def update(self, dt):
        self.x  += self.vx * dt * 60
        self.y  += self.vy * dt * 60
        self.vy += 0.2 * dt * 60
        self.vx *= (FLOOR_FRIC ** (dt * 60))
        self.life -= dt
        return self.life > 0

    def draw(self, surf):
        alpha = max(0, self.life / self.max_life)
        r = max(1, int(self.r * alpha))
        col = tuple(int(c * alpha) for c in self.color)
        pygame.draw.circle(surf, col, (int(self.x), int(self.y)), r)


def spawn_particles(particles, x, y, color, count=10, speed=4):
    for _ in range(count):
        particles.append(Particle(x, y, color, r=random.randint(2, 5)))


def burst_particles(particles, x, y, color, count=30):
    for i in range(count):
        angle = (i / count) * math.tau
        spd   = random.uniform(3, 10)
        particles.append(Particle(x, y, color,
                                  vx=math.cos(angle) * spd,
                                  vy=math.sin(angle) * spd - 3,
                                  r=random.randint(2, 5)))


# ═══════════════════════════════════════════════════════
#  PROJECTILES
# ═══════════════════════════════════════════════════════
class Projectile:
    def __init__(self, x, y, vx, vy, owner, dmg, kb, color,
                 kind="bolt", life=2.0, w=12, h=12, slow=False):
        self.x = x; self.y = y
        self.vx = vx; self.vy = vy
        self.owner = owner
        self.dmg   = dmg
        self.kb    = kb
        self.color = color
        self.kind  = kind
        self.life  = life
        self.w     = w; self.h = h
        self.slow  = slow

    def update(self, dt):
        self.x    += self.vx * dt * 60
        self.y    += self.vy * dt * 60
        if self.kind == "boulder":
            self.vy += 0.5 * dt * 60
        self.life -= dt
        return self.life > 0

    def draw(self, surf):
        glow_surf = pygame.Surface((self.w * 4, self.h * 4), pygame.SRCALPHA)
        cx, cy = self.w * 2, self.h * 2
        if self.kind == "hex":
            pts = [(cx + math.cos(i / 6 * math.tau) * self.w,
                    cy + math.sin(i / 6 * math.tau) * self.h) for i in range(6)]
            pygame.draw.polygon(glow_surf, (*self.color, 200), pts)
        elif self.kind == "wave":
            pygame.draw.rect(glow_surf, (*self.color, 180),
                             (0, cy - self.h, self.w * 4, self.h))
        elif self.kind == "boulder":
            pygame.draw.circle(glow_surf, (*self.color, 220), (cx, cy), self.w)
        else:
            pygame.draw.circle(glow_surf, (*self.color, 220), (cx, cy), self.w // 2)
        surf.blit(glow_surf, (int(self.x) - self.w * 2, int(self.y) - self.h * 2))

    def rect(self):
        return pygame.Rect(self.x - self.w, self.y - self.h, self.w * 2, self.h * 2)


# ═══════════════════════════════════════════════════════
#  VISUAL EFFECTS
# ═══════════════════════════════════════════════════════
class Effect:
    def __init__(self, kind, **kwargs):
        self.kind = kind
        self.life = kwargs.pop("life", 0.5)
        self.max_life = self.life
        for k, v in kwargs.items():
            setattr(self, k, v)

    def update(self, dt):
        self.life -= dt
        if self.kind == "meteor" and self.life > 0:
            self.y += self.vy * dt * 60
        return self.life > 0

    def draw(self, surf):
        alpha = max(0.0, self.life / self.max_life)
        if self.kind == "afterimage":
            col = tuple(int(c * alpha * 0.5) for c in self.color)
            _draw_stickman(surf, self.x, self.y, col, 1, scale=0.85)
        elif self.kind == "lightning":
            if alpha > 0:
                col = (255, 238, 100)
                pts = _lightning_pts(self.x1, self.y1, self.x2, self.y2, 6)
                pygame.draw.lines(surf, col, False, pts, 2)
        elif self.kind == "hit_spark":
            for i in range(6):
                ang = (i / 6) * math.tau
                r1, r2 = 10, 22
                x1 = int(self.x + math.cos(ang) * r1)
                y1 = int(self.y + math.sin(ang) * r1)
                x2 = int(self.x + math.cos(ang) * r2)
                y2 = int(self.y + math.sin(ang) * r2)
                col = tuple(int(c * alpha) for c in WHITE)
                pygame.draw.line(surf, col, (x1, y1), (x2, y2), 2)
        elif self.kind == "meteor":
            col = tuple(int(c * min(1, alpha * 2)) for c in (255, 80, 0))
            pygame.draw.circle(surf, col, (int(self.x), int(self.y)), 18)
        elif self.kind == "tether":
            col = tuple(int(c * alpha) for c in self.color)
            pygame.draw.line(surf, col,
                             (int(self.x1), int(self.y1)),
                             (int(self.x2), int(self.y2)), 3)
        elif self.kind == "clone":
            col = tuple(int(c * alpha * 0.5) for c in self.color)
            _draw_stickman(surf, self.x, self.y, col, 1, facing=1)
        elif self.kind == "ko_text":
            a = int(255 * alpha)
            txt = FONT_HUGE.render("K.O.!", True, (255, 200, 0))
            txt.set_alpha(a)
            surf.blit(txt, txt.get_rect(center=(SCREEN_W // 2, SCREEN_H // 2 - 60)))
        elif self.kind == "quake":
            pass  # handled via particles


def _lightning_pts(x1, y1, x2, y2, segs):
    pts = [(x1, y1)]
    for i in range(1, segs):
        t = i / segs
        mx = x1 + (x2 - x1) * t + random.randint(-25, 25)
        my = y1 + (y2 - y1) * t + random.randint(-25, 25)
        pts.append((mx, my))
    pts.append((x2, y2))
    return pts


# ═══════════════════════════════════════════════════════
#  DRAW STICKMAN (standalone helper)
# ═══════════════════════════════════════════════════════
def _draw_stickman(surf, x, y, color, lw=3, facing=1, attacking=False,
                   walk_frame=0, scale=1.0, powered=False):
    """Draw a stickman centered at (x, y) where y is the feet position."""
    # Stickman body proportions (relative to feet at y=0)
    HEAD_R   = int(11 * scale)
    BODY_TOP = int(-38 * scale)   # neck
    BODY_BOT = int(-14 * scale)   # hips
    HEAD_CY  = int(-50 * scale)   # head center

    def pt(dx, dy):
        return (int(x + dx * facing * scale), int(y + dy * scale))

    # Head
    pygame.draw.circle(surf, color, pt(0, HEAD_CY), HEAD_R, lw)

    # Body
    pygame.draw.line(surf, color, pt(0, BODY_TOP), pt(0, BODY_BOT), lw)

    # Arms
    if attacking:
        pygame.draw.line(surf, color, pt(0, -32), pt(30, -22), lw)
        pygame.draw.line(surf, color, pt(30, -22), pt(50, -28), lw)
        pygame.draw.line(surf, color, pt(0, -32), pt(-18, -42), lw)
    else:
        pygame.draw.line(surf, color, pt(0, -32), pt(-20, -20), lw)
        pygame.draw.line(surf, color, pt(0, -32), pt(18, -20), lw)

    # Legs with walk cycle
    ls = math.sin(walk_frame) * 12
    pygame.draw.line(surf, color, pt(0, -14), pt(-8 + ls, 8), lw)
    pygame.draw.line(surf, color, pt(-8 + ls, 8), pt(-10 + ls / 2, 22), lw)
    pygame.draw.line(surf, color, pt(0, -14), pt(8 - ls, 8), lw)
    pygame.draw.line(surf, color, pt(8 - ls, 8), pt(10 - ls / 2, 22), lw)

    if powered:
        # Draw powered glow ring
        pygame.draw.circle(surf, tuple(min(255, c + 80) for c in color),
                           (int(x), int(y + HEAD_CY)), HEAD_R + 4, 2)


# ═══════════════════════════════════════════════════════
#  PLAYER
# ═══════════════════════════════════════════════════════
class Player:
    def __init__(self, char_idx, x, is_p2=False):
        self.char     = CHARACTERS[char_idx]
        self.char_idx = char_idx
        self.x        = float(x)
        self.y        = float(floor_y())
        self.vx       = 0.0
        self.vy       = 0.0
        self.on_ground = False
        self.facing    = -1 if is_p2 else 1
        self.is_p2     = is_p2

        self.damage     = 0.0
        self.lives      = 3
        self.hit_stun   = 0.0
        self.invincible = 0.0
        self.attacking  = 0.0
        self.jumps_left = 2
        self.cooldowns  = [0.0, 0.0, 0.0, 0.0]
        self.dead       = False
        self.death_timer = 0.0
        self.powered    = False
        self.power_timer = 0.0
        self.iron_wall  = False
        self.walk_frame = 0.0

        # Input state flags (to detect rising edges)
        self._up_held   = False
        self._pu_held   = False
        self._ab_held   = [False, False, False, False]

    # ── properties ──────────────────────────────────────
    @property
    def speed(self):
        return self.char["speed"] * (1.35 if self.powered else 1.0)

    @property
    def jump_power(self):
        return self.char["jump"]

    @property
    def weight(self):
        return self.char["weight"]

    @property
    def color(self):
        return self.char["color"]

    # ── update ──────────────────────────────────────────
    def update(self, dt, other, keys_state, net_input=None):
        if self.dead:
            self.death_timer -= dt
            if self.death_timer <= 0:
                self.respawn()
            return

        if self.hit_stun > 0:   self.hit_stun   -= dt
        if self.invincible > 0: self.invincible -= dt
        if self.attacking > 0:  self.attacking  -= dt
        if self.powered:
            self.power_timer -= dt
            if self.power_timer <= 0:
                self.powered = False
        for i in range(4):
            if self.cooldowns[i] > 0:
                self.cooldowns[i] -= dt

        # gravity
        self.vy += GRAVITY * self.weight * dt * 60
        if self.vy > MAX_FALL:
            self.vy = MAX_FALL

        self.x += self.vx * dt * 60
        self.y += self.vy * dt * 60

        # floor
        fy = floor_y()
        if self.y >= fy:
            self.y        = fy
            self.vy       = 0
            self.on_ground = True
            self.jumps_left = 2
            self.vx      *= FLOOR_FRIC
        else:
            self.on_ground = False
            self.vx      *= AIR_FRIC

        # blast zones
        if (self.x < -300 or self.x > SCREEN_W + 300 or
                self.y > SCREEN_H + 300 or self.y < -500):
            return self.die(other)

        # input
        if self.hit_stun <= 0:
            self.handle_input(dt, other, keys_state, net_input)

        if self.on_ground and abs(self.vx) > 0.5:
            self.walk_frame += dt * abs(self.vx) * 0.25

    def handle_input(self, dt, other, keys_state, net_input):
        left, right, up, down, punch, ab = self._read_input(keys_state, net_input)

        if left:
            self.vx   -= self.speed * 0.5
            self.facing = -1
        if right:
            self.vx   += self.speed * 0.5
            self.facing = 1

        # clamp speed
        ms = self.speed * 2.0
        self.vx = max(-ms, min(ms, self.vx))

        # jump
        if up and not self._up_held and self.jumps_left > 0:
            self.vy         = -self.jump_power
            self.jumps_left -= 1
            self._up_held   = True
        if not up:
            self._up_held = False

        # punch
        if punch and not self._pu_held and self.attacking <= 0:
            self._basic_attack(other, down)
            self._pu_held = True
        if not punch:
            self._pu_held = False

        # abilities
        for i, pressed in enumerate(ab):
            if pressed and not self._ab_held[i] and self.cooldowns[i] <= 0 and self.attacking <= 0:
                self.use_ability(i, other)
                self._ab_held[i] = True
            if not pressed:
                self._ab_held[i] = False

    def _read_input(self, keys_state, net_input):
        """Returns (left, right, up, down, punch, [ab0,ab1,ab2,ab3])"""
        if net_input is not None:
            ni = net_input
            return (ni.get("left"), ni.get("right"), ni.get("up"), ni.get("down"),
                    ni.get("punch"), ni.get("ab", [False]*4))

        if not self.is_p2:
            K = pygame.K_a, pygame.K_d, pygame.K_w, pygame.K_s
            ab_keys = [pygame.K_f, pygame.K_g, pygame.K_h, pygame.K_j]
            pu_key  = pygame.K_e
        else:
            K = pygame.K_LEFT, pygame.K_RIGHT, pygame.K_UP, pygame.K_DOWN
            ab_keys = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]
            pu_key  = pygame.K_0

        ks = keys_state
        return (ks[K[0]], ks[K[1]], ks[K[2]], ks[K[3]],
                ks[pu_key], [ks[k] for k in ab_keys])

    def _basic_attack(self, other, down):
        self.attacking  = 0.3
        dx = other.x - self.x
        dy = other.y - self.y
        dist = math.hypot(dx, dy)
        if dist < 90 and other.invincible <= 0:
            dmg = 6 + random.uniform(0, 4)
            kb  = 0.2 + self.damage / 300
            if self.powered:
                dmg *= 1.5
                kb  *= 1.4
            other.take_hit(dmg, self.facing * (5 + kb * 4), -4 - kb * 2, False)
            return True
        return False

    def use_ability(self, idx, other, game=None):
        ab = self.char["abilities"][idx]
        self.cooldowns[idx] = ab["cd"]
        self.attacking      = 0.4
        cid = self.char["id"]

        if cid == "phantom":
            if idx == 0:    # Blink
                self.x += self.facing * 160
            elif idx == 1:  # Shadow Slash
                if abs(other.x - self.x) < 130:
                    other.take_hit(18, self.facing * 8, -6, False)
            elif idx == 2:  # Phase Dash
                self.invincible = 0.8
                self.vx         = self.facing * 15
            elif idx == 3:  # Void Burst
                if abs(other.x - self.x) < 190:
                    other.take_hit(30, self.facing * 12, -10, True)

        elif cid == "blaze":
            if idx == 0:    # Flame Dash
                self.vx = self.facing * 18
                if abs(other.x - self.x) < 110:
                    other.take_hit(14, self.facing * 7, -5, False)
            elif idx == 1:  # Fire Wave  → returns projectile
                return Projectile(self.x, floor_y() - 10,
                                  self.facing * 9, 0, self,
                                  16, 8, (255, 80, 0), "wave",
                                  life=1.4, w=55, h=18)
            elif idx == 2:  # Combustion
                self.powered     = True
                self.power_timer = 5.0
            elif idx == 3:  # Meteor → returns effect
                return Effect("meteor", x=other.x, y=-60, vy=18,
                              life=99, owner=self, color=(255, 80, 0))

        elif cid == "volt":
            if idx == 0:    # Thunder Jab
                if abs(other.x - self.x) < 110:
                    other.take_hit(10, self.facing * 6, -3, False)
                return Effect("lightning",
                              x1=self.x, y1=self.y - 40,
                              x2=other.x, y2=other.y - 40, life=0.25)
            elif idx == 1:  # Chain Lightning
                if abs(other.x - self.x) < 230:
                    other.take_hit(20, self.facing * 10, -8, False)
                return Effect("lightning",
                              x1=self.x, y1=self.y - 40,
                              x2=other.x, y2=other.y - 40, life=0.3)
            elif idx == 2:  # Static Field
                if abs(other.x - self.x) < 170:
                    other.hit_stun = 1.2
                    other.vx      *= 0.2
            elif idx == 3:  # Overcharge
                self.powered     = True
                self.power_timer = 4.0
                if abs(other.x - self.x) < 210:
                    other.take_hit(25, self.facing * 14, -10, True)

        elif cid == "titan":
            if idx == 0:    # Ground Slam
                if self.on_ground:
                    if abs(other.x - self.x) < 210:
                        other.take_hit(22, self.facing * 6, -12, False)
                else:
                    self.vy = 20
            elif idx == 1:  # Boulder Throw
                return Projectile(self.x, self.y - 40,
                                  self.facing * 11, -5, self,
                                  24, 12, (150, 150, 150), "boulder",
                                  life=2.0, w=20, h=20)
            elif idx == 2:  # Iron Wall
                self.iron_wall  = True
                self.invincible = 2.0
            elif idx == 3:  # Seismic Crush
                if abs(other.x - self.x) < 310:
                    other.take_hit(40, self.facing * 10, -15, True)

        elif cid == "specter":
            if idx == 0:    # Hex Shot
                return Projectile(self.x, self.y - 30,
                                  self.facing * 8, 0, self,
                                  12, 5, (200, 68, 255), "hex",
                                  life=2.5, w=12, h=12, slow=True)
            elif idx == 1:  # Mirror Twin → clone effect
                return Effect("clone", x=self.x, y=self.y,
                              color=self.color, other=other,
                              owner=self, life=3.0)
            elif idx == 2:  # Soul Drain
                dist = math.hypot(other.x - self.x, other.y - self.y)
                if dist < 170:
                    other.damage = max(0, other.damage - 15)
                    self.damage  = max(0, self.damage - 10)
                    return Effect("tether",
                                  x1=self.x, y1=self.y - 40,
                                  x2=other.x, y2=other.y - 40,
                                  color=(200, 68, 255), life=0.6)
            elif idx == 3:  # Nightmare
                other.vx       += random.uniform(-15, 15)
                other.vy       -= 14
                other.hit_stun  = 0.8
                other.damage   += 20
                return Effect("lightning",
                              x1=self.x, y1=self.y - 40,
                              x2=other.x, y2=other.y - 40, life=0.35)
        return None

    def take_hit(self, dmg, kbx, kby, strong):
        if self.invincible > 0:
            return
        if self.iron_wall:
            self.iron_wall = False
            return
        self.damage   += dmg
        m              = 1 + self.damage / 80
        self.vx       += kbx * m
        self.vy       += kby * m
        self.hit_stun  = 0.6 if strong else 0.35
        self.invincible = 0.2

    def die(self, other):
        self.lives      -= 1
        self.dead        = True
        self.death_timer = 1.5
        self.damage      = 0
        return self.lives <= 0   # True = game over

    def respawn(self):
        self.dead       = False
        self.x          = SCREEN_W * 0.7 if self.is_p2 else SCREEN_W * 0.3
        self.y          = SCREEN_H * 0.2
        self.vx         = self.vy = 0
        self.invincible = 2.0
        self.iron_wall  = False
        self.powered    = False

    def draw(self, surf):
        if self.dead:
            return
        # Flicker when invincible
        if self.invincible > 0:
            if int(time.time() * 12) % 2 == 0:
                return

        lw = 5 if self.char["id"] == "titan" else 3
        _draw_stickman(surf, self.x, self.y, self.color, lw,
                       self.facing, self.attacking > 0,
                       self.walk_frame, powered=self.powered)

        # Iron wall ring
        if self.iron_wall:
            pygame.draw.circle(surf, WHITE,
                               (int(self.x), int(self.y - 25)), 42, 2)

        # Damage label
        if self.damage > 0:
            dmg_col = (WHITE if self.damage < 50
                       else (255, 180, 0) if self.damage < 100
                       else (255, 60, 60))
            txt = FONT_SMALL.render(f"{int(self.damage)}%", True, dmg_col)
            surf.blit(txt, txt.get_rect(centerx=int(self.x),
                                        bottom=int(self.y - 68)))

    def serialize(self):
        return {
            "x": round(self.x), "y": round(self.y),
            "vx": round(self.vx, 2), "vy": round(self.vy, 2),
            "facing": self.facing,
            "damage": round(self.damage),
            "lives": self.lives,
            "hit_stun": round(self.hit_stun, 2),
            "invincible": round(self.invincible, 2),
            "attacking": round(self.attacking, 2),
            "dead": self.dead,
            "powered": self.powered,
            "iron_wall": self.iron_wall,
            "on_ground": self.on_ground,
            "walk_frame": round(self.walk_frame, 1),
        }

    def apply_state(self, s):
        self.x          = s["x"];       self.y          = s["y"]
        self.vx         = s["vx"];      self.vy         = s["vy"]
        self.facing     = s["facing"];  self.damage     = s["damage"]
        self.lives      = s["lives"];   self.hit_stun   = s["hit_stun"]
        self.invincible = s["invincible"]; self.attacking = s["attacking"]
        self.dead       = s["dead"];    self.powered    = s["powered"]
        self.iron_wall  = s["iron_wall"]; self.on_ground = s["on_ground"]
        self.walk_frame = s["walk_frame"]


# ═══════════════════════════════════════════════════════
#  STAGE HELPERS
# ═══════════════════════════════════════════════════════
_stars = []
def init_stars():
    global _stars
    _stars = [(random.randint(0, SCREEN_W), random.randint(0, SCREEN_H - 150),
               random.uniform(0.5, 2.0)) for _ in range(180)]

_city_pts = [(0, 0), (0.05, 0.22), (0.09, 0.18), (0.13, 0.25),
             (0.17, 0.1), (0.21, 0.28), (0.27, 0.2), (0.32, 0.3),
             (0.38, 0.15), (0.43, 0.22), (0.5, 0.32), (0.56, 0.2),
             (0.62, 0.27), (0.68, 0.18), (0.73, 0.25), (0.79, 0.12),
             (0.83, 0.28), (0.88, 0.2), (0.92, 0.16), (0.96, 0.22), (1, 0)]

def floor_y():
    return SCREEN_H - int(SCREEN_H * 0.115)

def draw_stage(surf):
    fy = floor_y()
    # Background gradient
    for i in range(SCREEN_H):
        t = i / SCREEN_H
        r = int(10 * (1 - t) + 26 * t)
        g = int(0  * (1 - t) + 0  * t)
        b = int(20 * (1 - t) + 48 * t)
        pygame.draw.line(surf, (r, g, b), (0, i), (SCREEN_W, i))

    # Stars
    for sx, sy, sr in _stars:
        if sy < fy - 30:
            pygame.draw.circle(surf, (200, 200, 230), (sx, sy), int(sr))

    # City silhouette
    city_pts = [(int(bx * SCREEN_W), int(fy - bh * fy * 0.4))
                for bx, bh in _city_pts]
    city_pts = [(0, fy)] + city_pts + [(SCREEN_W, fy)]
    pygame.draw.polygon(surf, (10, 0, 26), city_pts)

    # Neon grid
    grid_color = (60, 0, 120)
    for gx in range(STAGE_PAD, SCREEN_W - STAGE_PAD + 1, 60):
        end_x = SCREEN_W // 2 + (gx - SCREEN_W // 2) * 0.3
        pygame.draw.line(surf, grid_color, (gx, fy), (int(end_x), SCREEN_H), 1)
    for gy in range(fy, SCREEN_H, 28):
        t = (gy - fy) / (SCREEN_H - fy)
        lx = int(STAGE_PAD + (SCREEN_W // 2 - STAGE_PAD) * t * 0.7)
        rx = int(SCREEN_W - STAGE_PAD - (SCREEN_W - STAGE_PAD - SCREEN_W // 2) * t * 0.7)
        pygame.draw.line(surf, grid_color, (lx, gy), (rx, gy), 1)

    # Floor platform
    fw = SCREEN_W - STAGE_PAD * 2
    pygame.draw.rect(surf, (100, 30, 180), (STAGE_PAD, fy, fw, 16))
    pygame.draw.rect(surf, (136, 68, 255), (STAGE_PAD, fy, fw, 3))
    # Glow line
    pygame.draw.line(surf, (210, 140, 255), (STAGE_PAD, fy), (SCREEN_W - STAGE_PAD, fy), 3)
    # Pillars
    pygame.draw.rect(surf, (153, 85, 255), (STAGE_PAD - 8, fy, 8, 24))
    pygame.draw.rect(surf, (153, 85, 255), (SCREEN_W - STAGE_PAD, fy, 8, 24))

    # Blast zone indicator (subtle dashes)
    for i in range(0, SCREEN_W, 20):
        if (i // 20) % 2 == 0:
            pygame.draw.line(surf, (80, 20, 20), (i, 25), (i + 10, 25), 1)
            pygame.draw.line(surf, (80, 20, 20), (i, SCREEN_H - 20), (i + 10, SCREEN_H - 20), 1)

# ═══════════════════════════════════════════════════════
#  UI HELPERS
# ═══════════════════════════════════════════════════════
def draw_text(surf, text, font, color, x, y, anchor="topleft"):
    txt = font.render(text, True, color)
    rect = txt.get_rect(**{anchor: (x, y)})
    surf.blit(txt, rect)
    return rect

def draw_button(surf, text, rect, color, hover=False):
    border_col = tuple(min(255, c + 60) for c in color) if hover else color
    bg_col     = tuple(min(255, c + 20) for c in PANEL) if hover else PANEL
    pygame.draw.rect(surf, bg_col, rect, border_radius=6)
    pygame.draw.rect(surf, border_col, rect, 2, border_radius=6)
    txt = FONT_MED.render(text, True, WHITE if not hover else border_col)
    surf.blit(txt, txt.get_rect(center=rect.center))

def draw_char_card(surf, char, rect, selected=False, sel_color=None):
    border = sel_color if selected else (50, 50, 70)
    pygame.draw.rect(surf, (15, 15, 25), rect, border_radius=8)
    pygame.draw.rect(surf, border, rect, 2, border_radius=8)
    # Mini stickman
    cx = rect.centerx
    cy = rect.top + rect.height // 2 - 10
    _draw_stickman(surf, cx, cy + 30, char["color"], 2, scale=0.75)
    draw_text(surf, char["name"], FONT_TINY, char["color"],
              rect.centerx, rect.bottom - 30, "midbottom")
    draw_text(surf, char["tag"], FONT_TINY, DIM,
              rect.centerx, rect.bottom - 14, "midbottom")

def draw_input_box(surf, rect, text, label="", active=False, center_text=False):
    pygame.draw.rect(surf, (10, 10, 18), rect, border_radius=6)
    border = ACCENT2 if active else (60, 60, 80)
    pygame.draw.rect(surf, border, rect, 2, border_radius=6)
    if label:
        draw_text(surf, label, FONT_TINY, DIM, rect.x, rect.y - 18)
    align = "center" if center_text else "midleft"
    pos   = rect.center if center_text else (rect.x + 10, rect.centery)
    font  = FONT_BIG if center_text else FONT_MED
    draw_text(surf, text, font, WHITE, pos[0], pos[1], align)
    # Cursor blink
    if active and int(time.time() * 2) % 2 == 0:
        tw = font.size(text)[0]
        cx = (rect.centerx + tw // 2 + 2) if center_text else (rect.x + 12 + tw)
        pygame.draw.line(surf, WHITE, (cx, rect.y + 8), (cx, rect.bottom - 8), 2)

# ═══════════════════════════════════════════════════════
#  HUD
# ═══════════════════════════════════════════════════════
def draw_hud(surf, players, game_timer):
    hud_h = max(58, int(SCREEN_H * 0.072))
    pygame.draw.rect(surf, PANEL, (0, 0, SCREEN_W, hud_h))
    pygame.draw.line(surf, (40, 40, 60), (0, hud_h), (SCREEN_W, hud_h), 1)

    for i, pl in enumerate(players):
        is_right = (i == 1)
        col = ACCENT2 if i == 0 else (255, 68, 204)
        pad = 20
        bar_w = 200

        if not is_right:
            nx = pad
            bx = pad
        else:
            nx = SCREEN_W - pad
            bx = SCREEN_W - pad - bar_w

        # Name + damage
        name_x = nx if not is_right else nx
        draw_text(surf, pl.char["name"], FONT_MED, col,
                  name_x, 8, "topright" if is_right else "topleft")

        dmg_str = f"{int(pl.damage)}%"
        dmg_col = (WHITE if pl.damage < 50 else
                   (255, 180, 0) if pl.damage < 100 else (255, 60, 60))
        draw_text(surf, dmg_str, FONT_BIG, dmg_col,
                  name_x + (-90 if is_right else 90), 5,
                  "topright" if is_right else "topleft")

        # Damage bar
        bar_fill = min(1.0, pl.damage / 150)
        pygame.draw.rect(surf, (30, 30, 40), (bx, 36, bar_w, 8), border_radius=4)
        if bar_fill > 0:
            fill_col = col
            pygame.draw.rect(surf, fill_col,
                             (bx, 36, int(bar_w * bar_fill), 8), border_radius=4)

        # Lives
        lives_y = 47
        for l in range(3):
            lx = bx + l * 14 if not is_right else bx + bar_w - l * 14 - 8
            alive = l < pl.lives
            pygame.draw.circle(surf, col if alive else (40, 40, 55),
                               (lx + 4, lives_y + 4), 4)

    # Timer
    mins = int(game_timer) // 60
    secs = int(game_timer) % 60
    draw_text(surf, f"{mins}:{secs:02d}", FONT_BIG, WHITE,
              SCREEN_W // 2, 12, "midtop")

    # Round label
    draw_text(surf, "ROUND 1", FONT_TINY, DIM, SCREEN_W // 2, 38, "midtop")


def draw_ability_bar(surf, players):
    bar_h = max(52, int(SCREEN_H * 0.065))
    bar_y = SCREEN_H - bar_h
    pygame.draw.rect(surf, PANEL, (0, bar_y, SCREEN_W, bar_h))
    pygame.draw.line(surf, (40, 40, 60), (0, bar_y), (SCREEN_W, bar_y), 1)

    key_labels_p1 = ["F", "G", "H", "J"]
    key_labels_p2 = ["1", "2", "3", "4"]

    for pi, pl in enumerate(players):
        is_right = (pi == 1)
        col      = ACCENT2 if pi == 0 else (255, 68, 204)
        ab_keys  = key_labels_p2 if is_right else key_labels_p1
        start_x  = SCREEN_W - 20 - 4 * 42 if is_right else 20

        for i, ab in enumerate(pl.char["abilities"]):
            x = start_x + i * 42 if not is_right else start_x + i * 42
            box = pygame.Rect(x, bar_y + 9, 36, 36)

            on_cd = pl.cooldowns[i] > 0
            bg    = (8, 16, 28) if not is_right else (20, 0, 28)
            pygame.draw.rect(surf, bg, box, border_radius=4)
            pygame.draw.rect(surf, col if not on_cd else (40, 40, 60), box, 2, border_radius=4)

            if on_cd:
                cd_frac = pl.cooldowns[i] / ab["cd"]
                cd_h    = int(36 * cd_frac)
                cd_box  = pygame.Rect(x, bar_y + 9 + (36 - cd_h), 36, cd_h)
                pygame.draw.rect(surf, (0, 0, 0, 160), cd_box, border_radius=4)

            draw_text(surf, ab_keys[i], FONT_TINY, col if not on_cd else DIM,
                      box.centerx, box.centery, "center")

        # Ability names below keys
        for i, ab in enumerate(pl.char["abilities"]):
            x   = start_x + i * 42 + 18
            lbl = ab["name"][:6]
            draw_text(surf, lbl, FONT_TINY, DIM, x, bar_y + 46, "midbottom")



# ═══════════════════════════════════════════════════════
#  SETTINGS SCREEN
# ═══════════════════════════════════════════════════════
class SettingsScreen:
    def __init__(self, on_apply):
        self.on_apply = on_apply   # callback(new_screen)
        self.sel_res  = CURRENT_RES_IDX
        self.fullscr  = FULLSCREEN

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            return "back"
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            return self._click(*event.pos)
        return None

    def _click(self, mx, my):
        sy = SCREEN_H / 720
        cx = SCREEN_W // 2

        # Resolution rows
        for i, (w, h, lbl) in enumerate(RESOLUTIONS):
            row = pygame.Rect(cx - int(200*sy), int((240 + i*64)*sy),
                              int(400*sy), int(52*sy))
            if row.collidepoint(mx, my):
                self.sel_res = i
                return None

        # Fullscreen toggle
        fs_box = pygame.Rect(cx - int(200*sy), int((240 + len(RESOLUTIONS)*64)*sy),
                             int(400*sy), int(52*sy))
        if fs_box.collidepoint(mx, my):
            self.fullscr = not self.fullscr
            return None

        # Apply button
        apply_btn = pygame.Rect(cx - int(130*sy), int(590*sy), int(260*sy), int(48*sy))
        if apply_btn.collidepoint(mx, my):
            return "apply"

        # Back button
        back_btn = pygame.Rect(cx - int(130*sy), int(648*sy), int(260*sy), int(44*sy))
        if back_btn.collidepoint(mx, my):
            return "back"

        return None

    def draw(self, surf):
        surf.fill(BG_COL)
        sy = SCREEN_H / 720
        cx = SCREEN_W // 2

        draw_text(surf, "SETTINGS", FONT_TITLE, (255, 100, 0), cx, int(55*sy), "midtop")
        draw_text(surf, "RESOLUTION", FONT_SMALL, DIM, cx, int(190*sy), "midtop")

        for i, (w, h, lbl) in enumerate(RESOLUTIONS):
            row = pygame.Rect(cx - int(200*sy), int((240 + i*64)*sy),
                              int(400*sy), int(52*sy))
            selected = (i == self.sel_res)
            bg  = (12, 24, 42) if selected else PANEL
            bdr = ACCENT2 if selected else (50, 50, 70)
            pygame.draw.rect(surf, bg,  row, border_radius=8)
            pygame.draw.rect(surf, bdr, row, 2, border_radius=8)
            col = WHITE if selected else DIM
            draw_text(surf, lbl, FONT_MED, col, row.centerx, row.centery, "center")
            if selected:
                draw_text(surf, "✓", FONT_MED, ACCENT2,
                          row.right - int(30*sy), row.centery, "center")

        # Fullscreen toggle
        fs_y = int((240 + len(RESOLUTIONS)*64)*sy)
        fs_box = pygame.Rect(cx - int(200*sy), fs_y, int(400*sy), int(52*sy))
        bg  = (12, 24, 42) if self.fullscr else PANEL
        bdr = ACCENT2 if self.fullscr else (50, 50, 70)
        pygame.draw.rect(surf, bg,  fs_box, border_radius=8)
        pygame.draw.rect(surf, bdr, fs_box, 2, border_radius=8)
        draw_text(surf, "FULLSCREEN  " + ("ON ✓" if self.fullscr else "OFF"),
                  FONT_MED, WHITE if self.fullscr else DIM,
                  fs_box.centerx, fs_box.centery, "center")

        # Apply
        apply_btn = pygame.Rect(cx - int(130*sy), int(590*sy), int(260*sy), int(48*sy))
        draw_button(surf, "APPLY", apply_btn, ACCENT)

        # Back
        back_btn = pygame.Rect(cx - int(130*sy), int(648*sy), int(260*sy), int(44*sy))
        draw_button(surf, "BACK", back_btn, (60, 60, 90))

        draw_text(surf, "ESC — Back", FONT_TINY, DIM, cx, int(706*sy), "midtop")


# ═══════════════════════════════════════════════════════
#  SCREENS
# ═══════════════════════════════════════════════════════
class LobbyScreen:
    CARD_W, CARD_H = 108, 148

    def __init__(self):
        self.mode = "local"   # "local" | "host" | "join"
        self.p1_char = 0
        self.p2_char = 0
        self.host_char = 0
        self.guest_char = 0
        # text input state
        self.server_url = DEFAULT_SERVER
        self.join_code  = ""
        self.active_input = None   # "url" | "code"
        # net state
        self.net_client  = None
        self.net_status  = ""
        self.net_err     = ""
        self.room_code   = ""
        self.waiting     = False
        self.ready       = False
        self.start_data  = None
        self.open_settings = False

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if self.active_input == "url":
                if event.key == pygame.K_BACKSPACE:
                    self.server_url = self.server_url[:-1]
                elif event.key == pygame.K_RETURN:
                    self.active_input = None
                elif event.unicode.isprintable():
                    self.server_url += event.unicode
            elif self.active_input == "code":
                if event.key == pygame.K_BACKSPACE:
                    self.join_code = self.join_code[:-1]
                elif event.key == pygame.K_RETURN:
                    self.active_input = None
                elif event.unicode.isdigit() and len(self.join_code) < 4:
                    self.join_code += event.unicode

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            mx, my = event.pos
            self._handle_click(mx, my)

    def _handle_click(self, mx, my):
        # Settings button
        sy2 = SCREEN_H / 720
        gear_btn = pygame.Rect(SCREEN_W - int(60*sy2), int(18*sy2), int(44*sy2), int(36*sy2))
        if gear_btn.collidepoint(mx, my):
            self.open_settings = True
            return

        # Mode tabs
        sy = SCREEN_H / 720
        for i, (m, label) in enumerate([("local","LOCAL"),("host","HOST"),("join","JOIN")]):
            r = pygame.Rect(SCREEN_W//2 - int(220*sy) + i*int(160*sy),
                            int(148*sy), int(130*sy), int(38*sy))
            if r.collidepoint(mx, my):
                self.mode = m
                self.net_err = ""
                return

        # Character cards
        self._check_char_clicks(mx, my)

        # Input boxes
        sy = SCREEN_H / 720
        cx = SCREEN_W // 2
        url_rect  = pygame.Rect(cx - int(220*sy), int(415*sy), int(440*sy), int(40*sy))
        code_rect = pygame.Rect(cx - int(90*sy),  int(475*sy), int(180*sy), int(48*sy))
        if self.mode in ("host", "join") and url_rect.collidepoint(mx, my):
            self.active_input = "url"
            return
        if self.mode == "join" and code_rect.collidepoint(mx, my):
            self.active_input = "code"
            return
        self.active_input = None

        # Buttons — all positions scaled to match draw
        sy  = SCREEN_H / 720
        cx  = SCREEN_W // 2
        bw, bh = int(260*sy), int(48*sy)
        if self.mode == "local":
            btn_rect = pygame.Rect(cx - bw//2, int(575*sy), bw, bh)
            if btn_rect.collidepoint(mx, my):
                self.ready = True
                self.start_data = {"p1": self.p1_char, "p2": self.p2_char}
        elif self.mode == "host" and not self.waiting:
            btn_rect = pygame.Rect(cx - bw//2, int(490*sy), bw, bh)
            if btn_rect.collidepoint(mx, my):
                self._do_host()
        elif self.mode == "join" and not self.waiting:
            btn_rect = pygame.Rect(cx - bw//2, int(548*sy), bw, bh)
            if btn_rect.collidepoint(mx, my):
                self._do_join()

    def _char_cards_rect(self, which):
        n = len(CHARACTERS)
        total_w = n * (self.CARD_W + 10) - 10
        start_x = SCREEN_W // 2 - total_w // 2
        y = 270 if which in ("p1","host") else 330
        cards = []
        for i in range(n):
            cards.append(pygame.Rect(start_x + i * (self.CARD_W + 10), y,
                                     self.CARD_W, self.CARD_H))
        return cards

    def _check_char_clicks(self, mx, my):
        sy  = SCREEN_H / 720
        cw  = int(self.CARD_W * sy)
        chh = int(self.CARD_H * sy)
        gap = int(10 * sy)
        n   = len(CHARACTERS)
        tw  = n * (cw + gap) - gap
        sx  = SCREEN_W // 2 - tw // 2

        if self.mode == "local":
            for attr, y_row in [("p1_char", int(230*sy)), ("p2_char", int(420*sy))]:
                for i in range(n):
                    r = pygame.Rect(sx + i*(cw+gap), y_row, cw, chh)
                    if r.collidepoint(mx, my):
                        setattr(self, attr, i)
        elif self.mode in ("host","join"):
            attr  = "host_char" if self.mode == "host" else "guest_char"
            y_row = int(230*sy)
            for i in range(n):
                r = pygame.Rect(sx + i*(cw+gap), y_row, cw, chh)
                if r.collidepoint(mx, my):
                    setattr(self, attr, i)

    def _do_host(self):
        if not HAS_WS:
            self.net_err = "websockets not installed  —  pip install websockets"; return
        self.net_err  = ""
        self.net_status = "Connecting to server…"
        self.waiting  = True
        self.net_client = NetClient()
        self.net_client.start(self.server_url)

    def _do_join(self):
        if not HAS_WS:
            self.net_err = "websockets not installed  —  pip install websockets"; return
        if len(self.join_code) != 4:
            self.net_err = "Enter a 4-digit room code"; return
        self.net_err  = ""
        self.net_status = "Connecting…"
        self.waiting  = True
        self.net_client = NetClient()
        self.net_client.start(self.server_url)

    def poll_net(self):
        """Call each frame while waiting. Returns None or start_data dict."""
        if not self.net_client:
            return None
        for msg in self.net_client.poll():
            t = msg.get("type")
            if t == "_connected":
                if self.mode == "host":
                    self.net_status = "Connected — creating room…"
                    self.net_client.send({"type": "create", "char": self.host_char})
                elif self.mode == "join":
                    self.net_status = "Connected — joining room…"
                    self.net_client.send({"type": "join",
                                          "code": self.join_code,
                                          "char": self.guest_char})
            elif t == "_error":
                self.net_err = msg.get("msg", "Connection failed")
                self.waiting = False
            elif t == "created":
                self.room_code  = msg["code"]
                self.net_status = f"Room created! Code: {msg['code']}"
            elif t == "error":
                self.net_err = msg.get("msg", "Error")
                self.waiting = False
            elif t == "start":
                self.ready     = True
                self.start_data = {
                    "p1": msg["p1"], "p2": msg["p2"],
                    "net_client": self.net_client,
                    "role": "host" if self.mode == "host" else "guest",
                }
                return self.start_data
        return None

    def draw(self, surf):
        surf.fill(BG_COL)
        cx   = SCREEN_W // 2
        sy   = SCREEN_H / 720   # scale factor

        # Title
        draw_text(surf, "STICK BRAWL", FONT_TITLE,
                  (255, 100, 0), cx, int(55*sy), "midtop")
        draw_text(surf, "PLATFORM FIGHTER", FONT_SMALL, DIM,
                  cx, int(115*sy), "midtop")
        # Settings gear button
        gear_btn = pygame.Rect(SCREEN_W - int(60*sy), int(18*sy), int(44*sy), int(36*sy))
        pygame.draw.rect(surf, PANEL, gear_btn, border_radius=6)
        pygame.draw.rect(surf, (60,60,80), gear_btn, 2, border_radius=6)
        draw_text(surf, "⚙", FONT_MED, DIM, gear_btn.centerx, gear_btn.centery, "center")

        # Mode tabs
        tab_w, tab_h = int(130*sy), int(38*sy)
        for i, (m, label) in enumerate([("local","LOCAL"),
                                         ("host", "HOST"),
                                         ("join", "JOIN")]):
            r = pygame.Rect(cx - int(220*sy) + i * int(160*sy),
                            int(148*sy), tab_w, tab_h)
            active = self.mode == m
            col    = ACCENT2 if active else (60, 60, 80)
            pygame.draw.rect(surf, PANEL if not active else (10, 20, 40), r, border_radius=6)
            pygame.draw.rect(surf, col, r, 2, border_radius=6)
            draw_text(surf, label, FONT_MED, col, r.centerx, r.centery, "center")

        # ── LOCAL ────────────────────────────────────────
        if self.mode == "local":
            draw_text(surf, "— PLAYER 1 —", FONT_SMALL, ACCENT2,
                      cx, int(210*sy), "midtop")
            self._draw_char_row(surf, "p1", self.p1_char, int(230*sy), ACCENT2, sy)

            draw_text(surf, "— PLAYER 2 —", FONT_SMALL, (255, 68, 204),
                      cx, int(400*sy), "midtop")
            self._draw_char_row(surf, "p2", self.p2_char, int(420*sy), (255, 68, 204), sy)

            btn = pygame.Rect(cx - int(130*sy), int(575*sy), int(260*sy), int(48*sy))
            draw_button(surf, "FIGHT!", btn, ACCENT)
            draw_text(surf, "P1: WASD + FGHJ + E      P2: ARROWS + 1234 + 0",
                      FONT_TINY, DIM, cx, int(640*sy), "midtop")

        # ── HOST ─────────────────────────────────────────
        elif self.mode == "host":
            draw_text(surf, "— YOUR CHARACTER —", FONT_SMALL, ACCENT2,
                      cx, int(210*sy), "midtop")
            self._draw_char_row(surf, "host", self.host_char, int(230*sy), ACCENT2, sy)

            url_rect = pygame.Rect(cx - int(220*sy), int(415*sy), int(440*sy), int(40*sy))
            draw_input_box(surf, url_rect, self.server_url,
                           "SERVER URL", self.active_input == "url")

            if not self.waiting:
                btn = pygame.Rect(cx - int(130*sy), int(490*sy), int(260*sy), int(48*sy))
                draw_button(surf, "CREATE ROOM", btn, ACCENT)
            else:
                if self.room_code:
                    draw_text(surf, "SHARE THIS CODE WITH OPPONENT:",
                              FONT_SMALL, DIM, cx, int(490*sy), "midtop")
                    draw_text(surf, self.room_code, FONT_TITLE, (255, 220, 0),
                              cx, int(525*sy), "midtop")
                draw_text(surf, self.net_status, FONT_SMALL, (100, 200, 255),
                          cx, int(590*sy), "midtop")

            if self.net_err:
                draw_text(surf, self.net_err, FONT_SMALL, ACCENT,
                          cx, int(560*sy), "midtop")

        # ── JOIN ─────────────────────────────────────────
        elif self.mode == "join":
            draw_text(surf, "— YOUR CHARACTER —", FONT_SMALL, (255, 68, 204),
                      cx, int(210*sy), "midtop")
            self._draw_char_row(surf, "guest", self.guest_char, int(230*sy), (255, 68, 204), sy)

            url_rect  = pygame.Rect(cx - int(220*sy), int(415*sy), int(440*sy), int(40*sy))
            code_rect = pygame.Rect(cx - int(90*sy),  int(475*sy), int(180*sy), int(48*sy))
            draw_input_box(surf, url_rect, self.server_url,
                           "SERVER URL", self.active_input == "url")
            draw_input_box(surf, code_rect, self.join_code,
                           "ROOM CODE", self.active_input == "code",
                           center_text=True)

            if not self.waiting:
                btn = pygame.Rect(cx - int(130*sy), int(548*sy), int(260*sy), int(48*sy))
                draw_button(surf, "JOIN & FIGHT", btn, ACCENT2)
            else:
                draw_text(surf, self.net_status, FONT_SMALL, (100, 200, 255),
                          cx, int(560*sy), "midtop")

            if self.net_err:
                draw_text(surf, self.net_err, FONT_SMALL, ACCENT,
                          cx, int(620*sy), "midtop")

    def _draw_char_row(self, surf, which, selected, y, sel_color, sy=1.0):
        cw   = int(self.CARD_W * sy)
        ch_h = int(self.CARD_H * sy)
        gap  = int(10 * sy)
        n    = len(CHARACTERS)
        tw   = n * (cw + gap) - gap
        sx   = SCREEN_W // 2 - tw // 2
        for i, ch in enumerate(CHARACTERS):
            r = pygame.Rect(sx + i * (cw + gap), y, cw, ch_h)
            draw_char_card(surf, ch, r, i == selected, sel_color)


# ═══════════════════════════════════════════════════════
#  GAME SCENE
# ═══════════════════════════════════════════════════════
class GameScene:
    GAME_TIME = 180.0  # 3 minutes
    SYNC_RATE = 1 / 30  # 30Hz state broadcast

    def __init__(self, p1_char, p2_char, net_client=None, net_role="local"):
        self.players = [
            Player(p1_char, SCREEN_W * 0.3, is_p2=False),
            Player(p2_char, SCREEN_W * 0.7, is_p2=True),
        ]
        self.players[1].facing = -1

        self.particles  = []
        self.projectiles= []
        self.effects    = []

        self.game_timer  = self.GAME_TIME
        self.game_over   = False
        self.winner      = None
        self.show_ko     = 0.0
        self.announce    = {"text": "", "color": WHITE, "timer": 0.0}

        self.net_client  = net_client
        self.net_role    = net_role   # "local" | "host" | "guest"
        self.sync_accum  = 0.0
        self.remote_input= {}

        # Stage background (pre-rendered)
        self.stage_surf  = pygame.Surface((SCREEN_W, SCREEN_H))
        draw_stage(self.stage_surf)

    def handle_event(self, event):
        pass  # key events handled via pygame.key.get_pressed()

    def update(self, dt):
        if self.game_over:
            return

        # Poll network
        self._poll_net(dt)

        keys = pygame.key.get_pressed()

        if self.net_role == "guest":
            # Guest: send input, skip physics (host is authoritative)
            self._send_guest_input(keys)
        else:
            # HOST or LOCAL: run full physics
            self.game_timer -= dt
            if self.game_timer <= 0:
                self._time_out()

            # Determine net input per player
            p1_net = None
            p2_net = self.remote_input if self.net_role == "host" else None

            other = [self.players[1], self.players[0]]
            for i, pl in enumerate(self.players):
                ni = [p1_net, p2_net][i]
                result = pl.update(dt, other[i], keys, net_input=ni)
                if result:  # player returned True = game over
                    pass

            # Check for kills
            for pl in self.players:
                if pl.dead and pl.lives <= 0:
                    winner = [p for p in self.players if p is not pl][0]
                    self._end_game(winner)
                    return

            # Update projectiles
            to_remove = []
            for proj in self.projectiles:
                if not proj.update(dt):
                    to_remove.append(proj)
                    continue
                pr = proj.rect()
                for pl in self.players:
                    if pl is proj.owner or pl.invincible > 0 or pl.dead:
                        continue
                    pl_rect = pygame.Rect(pl.x - 30, pl.y - 60, 60, 60)
                    if pr.colliderect(pl_rect):
                        kd = 1 if pl.x > proj.x else -1
                        pl.take_hit(proj.dmg, kd * proj.kb, -6, False)
                        if proj.slow:
                            pl.vx *= 0.3
                            pl.hit_stun += 0.3
                        spawn_particles(self.particles, proj.x, proj.y, proj.color)
                        to_remove.append(proj)
                        break
            for p in to_remove:
                if p in self.projectiles:
                    self.projectiles.remove(p)

            # Update effects
            to_remove = []
            for eff in self.effects:
                if not eff.update(dt):
                    to_remove.append(eff)
                    continue
                if eff.kind == "meteor":
                    if eff.y >= floor_y():
                        burst_particles(self.particles, eff.x, floor_y(),
                                        eff.color, 40)
                        for pl in self.players:
                            if pl is not eff.owner and not pl.dead:
                                if abs(pl.x - eff.x) < 130:
                                    pl.take_hit(35, (1 if pl.x > eff.x else -1) * 12,
                                                -14, True)
                        to_remove.append(eff)
                elif eff.kind == "clone":
                    other_pl = eff.other
                    if other_pl and not other_pl.dead:
                        if abs(other_pl.x - eff.x) < 110:
                            other_pl.take_hit(8,
                                              1 if other_pl.x > eff.x else -1,
                                              -3, False)
                            to_remove.append(eff)
            for e in to_remove:
                if e in self.effects:
                    self.effects.remove(e)

            # Broadcast state to guest
            if self.net_role == "host" and self.net_client:
                self.sync_accum += dt
                if self.sync_accum >= self.SYNC_RATE:
                    self.sync_accum = 0
                    self._broadcast_state()

        # Particles always update locally
        self.particles = [p for p in self.particles if p.update(dt)]

        # Timers
        if self.show_ko > 0:    self.show_ko    -= dt
        if self.announce["timer"] > 0: self.announce["timer"] -= dt

    def _poll_net(self, dt):
        if not self.net_client:
            return
        for msg in self.net_client.poll():
            t = msg.get("type")
            if t == "input":
                self.remote_input = msg
            elif t == "state" and self.net_role == "guest":
                self._apply_state(msg)
            elif t == "event":
                self._handle_net_event(msg)
            elif t == "disconnect":
                self.game_over = True
                self.winner    = None
                self.announce  = {"text": "OPPONENT DISCONNECTED",
                                  "color": ACCENT, "timer": 999}

    def _send_guest_input(self, keys):
        if not self.net_client:
            return
        self.net_client.send({
            "type":  "input",
            "left":  bool(keys[pygame.K_a]),
            "right": bool(keys[pygame.K_d]),
            "up":    bool(keys[pygame.K_w]),
            "down":  bool(keys[pygame.K_s]),
            "punch": bool(keys[pygame.K_e]),
            "ab":    [bool(keys[pygame.K_f]), bool(keys[pygame.K_g]),
                      bool(keys[pygame.K_h]), bool(keys[pygame.K_j])],
        })

    def _broadcast_state(self):
        self.net_client.send({
            "type":  "state",
            "timer": round(self.game_timer, 2),
            "p":     [pl.serialize() for pl in self.players],
        })

    def _apply_state(self, msg):
        for i, ps in enumerate(msg.get("p", [])):
            if i < len(self.players):
                self.players[i].apply_state(ps)
        self.game_timer = msg.get("timer", self.game_timer)

    def _handle_net_event(self, msg):
        ev = msg.get("ev")
        if ev == "ko":
            self.show_ko = 1.5
        elif ev == "ability":
            self.announce = {"text": msg["name"].upper(),
                             "color": tuple(msg["color"]), "timer": 1.2}
        elif ev == "win":
            wi = msg.get("winner_idx", 0)
            if wi < len(self.players):
                self._end_game(self.players[wi])

    def do_ability(self, player_idx, ability_idx):
        pl    = self.players[player_idx]
        other = self.players[1 - player_idx]
        result = pl.use_ability(ability_idx, other)
        ab_name = pl.char["abilities"][ability_idx]["name"]
        self.announce = {"text": ab_name.upper(),
                         "color": pl.color, "timer": 1.2}
        if self.net_role == "host":
            self.net_client and self.net_client.send({
                "type": "event", "ev": "ability",
                "name": ab_name, "color": list(pl.color),
            })
        if result is not None:
            if isinstance(result, Projectile):
                self.projectiles.append(result)
            elif isinstance(result, Effect):
                self.effects.append(result)
        # Spawn particles for most abilities
        spawn_particles(self.particles, pl.x, pl.y - 30, pl.color, 12)

    def handle_ability_keys(self, event):
        """Call on KEYDOWN events for ability triggering with particles/effects."""
        if self.net_role == "guest":
            return  # guest sends raw keys; host handles abilities
        for pi, pl in enumerate(self.players):
            if self.net_role == "host" and pi == 1:
                continue  # p2 input comes from remote when hosting
            if pi == 0:
                ab_keys = [pygame.K_f, pygame.K_g, pygame.K_h, pygame.K_j]
            else:
                ab_keys = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]
            for i, k in enumerate(ab_keys):
                if event.key == k:
                    if pl.cooldowns[i] <= 0 and pl.attacking <= 0 and not pl.dead:
                        self.do_ability(pi, i)

    def _time_out(self):
        p1, p2 = self.players
        if p1.lives > p2.lives:
            self._end_game(p1)
        elif p2.lives > p1.lives:
            self._end_game(p2)
        elif p1.damage < p2.damage:
            self._end_game(p1)
        else:
            self._end_game(p2)

    def _end_game(self, winner):
        self.game_over = True
        self.winner    = winner
        wi             = self.players.index(winner)
        if self.net_role == "host" and self.net_client:
            self.net_client.send({"type": "event", "ev": "win", "winner_idx": wi})

    def do_ko(self):
        self.show_ko = 1.5
        if self.net_role == "host" and self.net_client:
            self.net_client.send({"type": "event", "ev": "ko"})

    def draw(self, surf):
        # Stage
        surf.blit(self.stage_surf, (0, 0))

        # Particles
        for p in self.particles:
            p.draw(surf)

        # Effects
        for e in self.effects:
            e.draw(surf)

        # Projectiles
        for proj in self.projectiles:
            proj.draw(surf)

        # Players
        for pl in self.players:
            pl.draw(surf)

        # KO text
        if self.show_ko > 0:
            alpha = min(1.0, self.show_ko)
            ko = FONT_HUGE.render("K.O.!", True, (255, 200, 0))
            ko.set_alpha(int(255 * alpha))
            surf.blit(ko, ko.get_rect(center=(SCREEN_W // 2, SCREEN_H // 2 - 60)))

        # Ability announce
        if self.announce["timer"] > 0:
            alpha = min(1.0, self.announce["timer"])
            atxt  = FONT_BIG.render(self.announce["text"], True, self.announce["color"])
            atxt.set_alpha(int(255 * alpha))
            surf.blit(atxt, atxt.get_rect(midtop=(SCREEN_W // 2, 68)))

        # HUD
        draw_hud(surf, self.players, self.game_timer)
        draw_ability_bar(surf, self.players)

        # Game Over overlay
        if self.game_over and self.winner:
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 180))
            surf.blit(overlay, (0, 0))

            wcol = self.winner.color
            wlbl = "P2 WINS!" if self.winner.is_p2 else "P1 WINS!"
            draw_text(surf, wlbl, FONT_TITLE, wcol, SCREEN_W // 2, 240, "midtop")
            draw_text(surf, self.winner.char["name"] + " IS VICTORIOUS",
                      FONT_MED, DIM, SCREEN_W // 2, 320, "midtop")

            btn_r = pygame.Rect(SCREEN_W // 2 - 140, 400, 280, 50)
            btn_b = pygame.Rect(SCREEN_W // 2 - 140, 465, 280, 50)
            draw_button(surf, "REMATCH",       btn_r, ACCENT2)
            draw_button(surf, "BACK TO LOBBY", btn_b, (80, 80, 100))
            draw_text(surf, "[ R ] Rematch     [ ESC ] Lobby",
                      FONT_SMALL, DIM, SCREEN_W // 2, 530, "midtop")

        elif self.game_over:  # disconnect
            overlay = pygame.Surface((SCREEN_W, SCREEN_H), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, 200))
            surf.blit(overlay, (0, 0))
            draw_text(surf, "OPPONENT DISCONNECTED", FONT_BIG, ACCENT,
                      SCREEN_W // 2, SCREEN_H // 2 - 40, "midtop")
            draw_text(surf, "[ ESC ] Back to Lobby", FONT_SMALL, DIM,
                      SCREEN_W // 2, SCREEN_H // 2 + 20, "midtop")


# ═══════════════════════════════════════════════════════
#  MAIN GAME LOOP
# ═══════════════════════════════════════════════════════
def main():
    global SCREEN_W, SCREEN_H, CURRENT_RES_IDX, FULLSCREEN

    SCREEN_W, SCREEN_H, _ = RESOLUTIONS[CURRENT_RES_IDX]
    flags = (pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF) if FULLSCREEN else pygame.RESIZABLE
    screen = pygame.display.set_mode((SCREEN_W, SCREEN_H), flags)

    scale = SCREEN_H / 720.0
    init_fonts(scale)
    init_stars()

    pygame.display.set_caption("Stick Brawl")
    clock = pygame.time.Clock()

    # Start background update check immediately
    start_update_check()

    def apply_resolution():
        global SCREEN_W, SCREEN_H
        SCREEN_W, SCREEN_H, _ = RESOLUTIONS[CURRENT_RES_IDX]
        f = (pygame.FULLSCREEN | pygame.HWSURFACE | pygame.DOUBLEBUF) if FULLSCREEN else pygame.RESIZABLE
        return pygame.display.set_mode((SCREEN_W, SCREEN_H), f)

    scene         = LobbyScreen()
    settings      = None
    update_screen = None
    in_game       = False
    game          = None
    _shown_update = False   # only pop update screen once per launch

    while True:
        dt = clock.tick(FPS) / 1000.0
        dt = min(dt, 0.05)  # cap at 50ms

        # ── Events ────────────────────────────────────────
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()

            # Update screen events
            if update_screen is not None:
                update_screen.update(dt)
                result = update_screen.handle_event(event)
                if result == "skip":
                    update_screen = None
                continue

            # Settings screen events
            if settings is not None:
                result = settings.handle_event(event)
                if result == "back":
                    settings = None
                elif result == "apply":
                    CURRENT_RES_IDX = settings.sel_res
                    FULLSCREEN      = settings.fullscr
                    screen = apply_resolution()
                    scale2 = SCREEN_H / 720.0
                    init_fonts(scale2)
                    init_stars()
                    settings = None
                    scene    = LobbyScreen()
                continue   # don't process other events while in settings

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    if in_game:
                        if game.net_client:
                            game.net_client.close()
                        in_game = False
                        scene   = LobbyScreen()
                    else:
                        pygame.quit(); sys.exit()
                elif event.key == pygame.K_F11:
                    pygame.display.toggle_fullscreen()

            if in_game and game:
                if event.type == pygame.KEYDOWN:
                    game.handle_ability_keys(event)
                    if game.game_over and game.winner:
                        if event.key == pygame.K_r:
                            # Rematch
                            p1i = game.players[0].char_idx
                            p2i = game.players[1].char_idx
                            game = GameScene(p1i, p2i,
                                             game.net_client, game.net_role)
                    if event.type == pygame.MOUSEBUTTONDOWN:
                        if game.game_over and game.winner:
                            btn_r = pygame.Rect(SCREEN_W//2-140, 400, 280, 50)
                            btn_b = pygame.Rect(SCREEN_W//2-140, 465, 280, 50)
                            mx, my = event.pos
                            if btn_r.collidepoint(mx, my):
                                p1i = game.players[0].char_idx
                                p2i = game.players[1].char_idx
                                game = GameScene(p1i, p2i, game.net_client, game.net_role)
                            elif btn_b.collidepoint(mx, my):
                                if game.net_client: game.net_client.close()
                                in_game = False
                                scene   = LobbyScreen()
            else:
                scene.handle_event(event)
                if event.type == pygame.MOUSEBUTTONDOWN and in_game and game:
                    if game.game_over:
                        mx, my = event.pos
                        btn_b  = pygame.Rect(SCREEN_W//2-140, 465, 280, 50)
                        if btn_b.collidepoint(mx, my):
                            if game.net_client: game.net_client.close()
                            in_game = False
                            scene   = LobbyScreen()

        # ── Update ────────────────────────────────────────
        if in_game and game:
            game.update(dt)
        else:
            # Lobby: check for settings open
            if hasattr(scene, 'open_settings') and scene.open_settings:
                scene.open_settings = False
                settings = SettingsScreen(None)

            # Pop update screen when check completes
            if not _shown_update and UPDATE_STATE == "available":
                update_screen = UpdateScreen()
                _shown_update = True

        # Lobby: check for game start
            start = scene.poll_net() if hasattr(scene, 'poll_net') else None
            if scene.ready or start:
                sd = start or scene.start_data
                game = GameScene(
                    sd["p1"], sd["p2"],
                    sd.get("net_client"),
                    sd.get("role", "local"),
                )
                in_game = True

        # ── Update screen tick (outside event loop)
        if update_screen is not None:
            update_screen.update(dt)

        # ── Draw ──────────────────────────────────────────
        if update_screen is not None:
            update_screen.draw(screen)
        elif settings is not None:
            settings.draw(screen)
        elif in_game and game:
            game.draw(screen)
        else:
            scene.draw(screen)

        pygame.display.flip()


if __name__ == "__main__":
    main()
