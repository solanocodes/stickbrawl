# Setting Up Auto-Updates with GitHub

## One-Time Setup (15 minutes)

### Step 1 — Create a GitHub account & repo
1. Go to https://github.com and sign up (free)
2. Click **New repository** → name it `stickbrawl` → **Public** → Create
3. Note your username and repo name (e.g. `seanm/stickbrawl`)

### Step 2 — Configure the game
Open `client/game.py` and find this near the top:

```python
GAME_VERSION = "1.0.0"
GITHUB_REPO  = "YOUR_USERNAME/YOUR_REPO"
```

Change `YOUR_USERNAME/YOUR_REPO` to match your GitHub, e.g.:
```python
GAME_VERSION = "1.0.0"
GITHUB_REPO  = "seanm/stickbrawl"
```

### Step 3 — Push to GitHub
Install Git from https://git-scm.com, then run in the `stickbrawl_pygame` folder:

```bash
git init
git add .
git commit -m "Initial release"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/stickbrawl.git
git push -u origin main
```

### Step 4 — Build and share the first EXE
Run `client/BUILD_EXE.bat` once to produce `StickBrawl.exe`.
Share this with your players — they only need to download manually this one time.
Every future update will be automatic!

---

## Releasing an Update

Whenever you want to push an update to all players:

### 1. Edit game.py — bump the version number
```python
GAME_VERSION = "1.1.0"   # ← change this
```

### 2. Commit and push a tag
```bash
git add client/game.py
git commit -m "Version 1.1.0 — describe what changed"
git tag v1.1.0
git push && git push --tags
```

### 3. GitHub builds the EXE automatically
- Go to your repo on GitHub → **Actions** tab
- You'll see the build running (~3 minutes)
- When done, a new Release appears under **Releases** with `StickBrawl.exe` attached

### 4. Players get notified automatically
- Next time any player launches the game, it checks GitHub in the background
- After ~3 seconds on the main menu, an **UPDATE AVAILABLE** screen pops up
- They click **UPDATE NOW** — it downloads and relaunches automatically
- No manual steps needed on their end!

---

## What Players See

```
┌─────────────────────────────────────┐
│         UPDATE AVAILABLE            │
│                                     │
│      v1.0.0  →  v1.1.0             │
│                                     │
│  WHAT'S NEW                         │
│  New character: REAPER              │
│  Fixed online multiplayer crash     │
│                                     │
│  [  ⬇  UPDATE NOW  ]               │
│  [  SKIP THIS UPDATE  ]             │
└─────────────────────────────────────┘
```

---

## Tips

- Edit the release notes in `.github/workflows/build-release.yml` 
  under the `body:` section — that text shows up in the update prompt
- Players who skip an update will be prompted again next launch
- The updater only works in the built `.exe`, not when running `python game.py`
- Make sure your GitHub repo is **Public** so the API works without auth
