"""
Run this to build StickBrawl.exe:
    py -3.12 build.py
"""
import subprocess
import sys
import os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

print("\n==========================================")
print("  STICK BRAWL - Building StickBrawl.exe")
print("==========================================\n")

# Install deps
for pkg in ["pygame", "websockets", "pyinstaller"]:
    print(f"Installing {pkg}...")
    subprocess.run([sys.executable, "-m", "pip", "install", pkg, "--quiet"], check=True)

print("\nBuilding EXE (this takes ~30 seconds)...\n")

# Run PyInstaller via Python module — avoids all path/arg issues
result = subprocess.run([
    sys.executable, "-m", "PyInstaller",
    "--onefile",
    "--windowed",
    "--name", "StickBrawl",
    "--distpath", ".",
    "--workpath", "build_tmp",
    "--specpath", "build_tmp",
    "--clean",
    "game.py"
])

# Cleanup
import shutil
if os.path.exists("build_tmp"):
    shutil.rmtree("build_tmp")

if result.returncode == 0 and os.path.exists("StickBrawl.exe"):
    print("\n==========================================")
    print("  SUCCESS! StickBrawl.exe is ready!")
    print("  Double-click it to play anytime.")
    print("==========================================\n")
else:
    print("\n[ERROR] Build failed — see above for details.\n")

input("Press Enter to close...")
