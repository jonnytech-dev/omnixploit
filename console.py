#!/usr/bin/env python3
"""
OmniXploit Console — Cyberpunk Neon Edition.
"""
import subprocess
import os
import sys
import shutil
from pathlib import Path

# ── Cyberpunk Neon Palette (RGB ANSI) ──
R  = "\033[0m"
B  = "\033[1m"
D  = "\033[2m"
CY = "\033[38;2;0;240;255m"       # 0,240,255 → Electric Cyan   #00F0FF
PU = "\033[38;2;176;38;255m"      # 176,38,255 → Neon Purple   #B026FF
PK = "\033[38;2;255;0;85m"        # 255,0,85 → Hot Pink       #FF0055
GR = "\033[38;2;0;255;136m"       # 0,255,136 → Neon Green    #00FF88
YL = "\033[38;2;255;215;0m"       # 255,215,0 → Warning Yellow #FFD700
RD = "\033[38;2;255;51;51m"       # 255,51,51 → Error Red     #FF3333
BG = "\033[48;2;10;10;18m"        # 10,10,18 → Very Dark BG   #0A0A12

def p(text="", color="", bold=False, dim=False):
    s = B if bold else ""
    if color: s += color
    if dim: s += D
    print(f"{s}{text}{R}")

def sep(char="\u2500", width=60):
    p(char * width, color=PU)

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

# ── Setup ──
BASE = Path(__file__).parent
POCS = BASE / "pocs"
POCS.mkdir(exist_ok=True)

# ── Catalogue ──
CATALOG = [
    [
        "PHPafterSHELL",
        [
            ["Murrez's Exploit", "phpaftershell", "murrez_php2shell", "run_exploit.sh", False],
            ["VABISMO's Exploit", "phpaftershell", "vabismo_phpaftershell", "run_exploit.sh", False],
        ],
    ],
    [
        "Example",
        [["Example Exploit", "example", "example_exploit", "run_exploit.py", True]],
    ],
]

# ── Banner ──
BANNER = f"""
{BG}{CY}{B}
  ╔══════════════════════════════════════════╗
  ║         O M N I X P L O I T              ║
  ║         C O N S O L E                    ║
  ╚══════════════════════════════════════════╝
{R}{BG}
  {PU}▸{R} {CY}cyberpunk.neon{R} {D}//{R} {PK}v1.3{R}
"""

# ── Modular Help System ──
def show_help():
    while True:
        clear()
        p("  OMNIXPLOIT HELP SYSTEM", bold=True, color=CY)
        sep()
        p("  What do you want to learn?", color=D)
        p(f"    {PU}[1]{R} {CY}How the Console Works{R}")
        p(f"    {PU}[2]{R} {CY}Managing Exploits (Adding/Removing){R}")
        p(f"    {PU}[3]{R} {CY}Virtual Environments & Dependencies{R}")
        p(f"    {PU}[4]{R} {CY}AI Context Files{R}")
        p(f"    {PU}[5]{R} {PK}Back to Main Menu{R}")
        
        choice = input("  Select topic: ").strip()
        
        p("")
        if choice == "1":
            p("  HOW THE CONSOLE WORKS", bold=True, color=CY)
            sep()
            p("""
    OmniXploit uses a three-tier directory structure:
    pocs/
      ├── <Category>/       (e.g., PHPafterSHELL, CVE-2023-XXXX)
      │   ├── description.txt (Explains the vulnerability)
      │   └── <Exploit>/    (e.g., Murrez's Exploit)
      │       ├── run_exploit.py/sh (The actual script)
      │       └── context.txt     (Background info for AI)
            """, dim=True)
            p("  Press Enter to continue...", color=D); input()
            
        elif choice == "2":
            p("  MANAGING EXPLOITS", bold=True, color=CY)
            sep()
            p("""
    1. Create the folder: pocs/<Category>/<Exploit>/
    2. Place your script (run_exploit.sh or .py) inside.
    3. If you need Python libraries, add a 'requirements.txt'.
    4. Edit 'console.py' to add the new exploit to the CATALOG list:
       ["Category Name", [
           ["Exploit Name", "category_folder", "exploit_folder", "script.sh", False]
       ]]
            """, dim=True)
            p("  Press Enter to continue...", color=D); input()
            
        elif choice == "3":
            p("  VIRTUAL ENVIRONMENTS", bold=True, color=CY)
            sep()
            p("""
    - Every time you run an exploit, OmniXploit creates a hidden '.venv' inside that exploit's folder.
    - If a 'requirements.txt' is present, dependencies are installed automatically.
    - This ensures each exploit runs in an isolated, clean environment.
            """, dim=True)
            p("  Press Enter to continue...", color=D); input()
            
        elif choice == "4":
            p("  AI CONTEXT FILES", bold=True, color=CY)
            sep()
            p("""
    - You can add a 'context.txt' file to any exploit folder.
    - This file should contain background info, CVE details, or usage notes.
    - When you select 'View AI Context' in the exploit menu, you can copy this text to paste into your own AI chat for deeper analysis.
            """, dim=True)
            p("  Press Enter to continue...", color=D); input()
            
        elif choice == "5":
            break
        else:
            p("  Invalid topic selected.", color=RD)

# ── Helpers ──
def get_venv_dir(d): return d / ".venv"
def get_venv_python(d): return d / "Scripts" / "python.exe" if sys.platform == "win32" else d / "bin" / "python"
def get_pip_path(d): return d / "Scripts" / "pip.exe" if sys.platform == "win32" else d / "bin" / "pip"

def setup_venv(exploit_dir):
    venv_dir = get_venv_dir(exploit_dir)
    if venv_dir.exists(): shutil.rmtree(venv_dir)
    p(f"  [~] Creating venv...", color=CY)
    try:
        subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True, capture_output=True)
        p("  [+] Venv ready.", color=GR)
    except subprocess.CalledProcessError:
        p("  [-] Venv failed.", color=RD)
        return None
    return venv_dir

def install_deps(venv_dir, exploit_dir):
    req = exploit_dir / "requirements.txt"
    if not req.exists(): return
    p("  [~] Installing requirements...", color=CY)
    try:
        subprocess.run([str(get_pip_path(venv_dir)), "install", "-r", str(req)], check=True, capture_output=True)
        p("  [+] Dependencies installed.", color=GR)
    except subprocess.CalledProcessError:
        p("  [-] Install failed. Continuing anyway.", color=YL)

# ── Menus ──
def show_desc(cat_name):
    desc = POCS / cat_name / "description.txt"
    p("")
    if desc.exists():
        p(f"  Description: {cat_name}", bold=True, color=CY)
        sep()
        with open(desc) as f: p(f.read(), dim=True)
    else:
        p(f"  [~] No description for '{cat_name}'.", color=PU)
    sep()
    p("  Press Enter to return...", color=D)
    input()

# ── Main Loop ──
clear()
p(BANNER)

while True:
    p("")
    p("  MAIN MENU", bold=True, color=CY)
    p("  ──────────────────────────────────────")
    p("  Navigation:")
    p(f"    {PU}[1]{R} {PK}{B}Quit{R}")
    p(f"    {PU}[2]{R} {CY}Browse Exploits{R}")
    p(f"    {PU}[3]{R} {PU}Help{R}")
    
    choice = input("  > ").strip()

    if choice == "1":
        p("  Exiting...", color=GR); sys.exit(0)
    elif choice == "3":
        show_help(); continue
    elif choice == "2":
        p("")
        p("  EXPLOIT CATEGORIES", bold=True, color=CY)
        p("  ──────────────────────────────────────")
        p("  Navigation:")
        p(f"    {PU}[1]{R} {PK}{B}Back to Main Menu{R}")
        
        p("  Categories:")
        for i, (cat, exps) in enumerate(CATALOG, 2):
            p(f"    {PU}[{i}]{R} {CY}{B}{cat}{R}")
        
        cat_sel = input("  Select category: ").strip()
        if cat_sel == "1" or cat_sel.lower() == "q": continue
        
        try:
            idx = int(cat_sel) - 2
            if idx < 0 or idx >= len(CATALOG): raise ValueError
        except ValueError:
            p("  Invalid selection.", color=RD); continue
            
        cat_name, exploits = CATALOG[idx]
        
        # ── Category Menu ──
        while True:
            p("")
            p(f"  {B}{cat_name}{R} MENU", bold=True, color=CY)
            p("  ──────────────────────────────────────")
            p("  Navigation:")
            p(f"    {PU}[1]{R} {PK}{B}Back to Main Menu{R}")
            p(f"    {PU}[2]{R} {CY}Category Description{R}")
            
            p("  Exploits:")
            for i, (name, cf, ef, scr, py) in enumerate(exploits, 3):
                p(f"    {PU}[{i}]{R} {CY}{name}{R}")
            
            exp_sel = input("  Select option: ").strip()
            
            if exp_sel == "1" or exp_sel.lower() == "q": break
            elif exp_sel == "2": show_desc(cat_name); continue
            else:
                try:
                    idx = int(exp_sel) - 3
                    if idx < 0 or idx >= len(exploits): raise ValueError
                except ValueError:
                    p("  Invalid selection.", color=RD); continue
                break

        name, cat_folder, exp_folder, script, is_python = exploits[idx]
        cat_dir = POCS / cat_folder
        exp_dir = cat_dir / exp_folder
        cat_dir.mkdir(parents=True, exist_ok=True)
        exp_dir.mkdir(parents=True, exist_ok=True)
        
        script_path = exp_dir / script
        ctx_path = exp_dir / "context.txt"
        has_ctx = ctx_path.exists()

        # ── Exploit Action Menu ──
        while True:
            p("")
            p(f"  {name} OPTIONS", bold=True, color=CY)
            p("  ──────────────────────────────────────")
            p("  Navigation:")
            p(f"    {PU}[1]{R} {PK}{B}Back to {cat_name} Menu{R}")
            
            p("  Context:")
            if has_ctx: 
                p(f"    {PU}[2]{R} {PU}View AI Context{R}")
            else:
                p(f"    {PU}[2]{R} {D}No AI Context Available{R}")
            p("  Actions:")
            run_n = 3 if has_ctx else 2
            p(f"    {PU}[{run_n}]{R} {GR}Run Exploit{R}")
            
            act = input("  Select action: ").strip()
            
            if act == "1": break
            elif act == "2" and has_ctx:
                p(""); sep()
                with open(ctx_path) as f: p(f.read(), dim=True)
                sep(); p("  Press Enter...", color=D); input()
            elif act == str(run_n):
                if not script_path.exists():
                    p(f"  [-] Script not found: {script}", color=RD)
                    p("  [!] Place it in pocs/{cat}/{exp}/", color=YL)
                    p("  Press Enter...", color=D); input(); continue
                
                p("")
                p(f"  {YL}WARNING: Running {name}.{R}", bold=True, color=YL)
                if input("  Type 'yes' to run: ").lower() != "yes":
                    p("  [!] Cancelled.", color=PU); continue
                
                p(f"  [+] Running {name}...", color=GR)
                sep()
                
                venv = setup_venv(exp_dir)
                if not venv: p("  [-] Venv error.", color=RD); continue
                
                install_deps(venv, exp_dir)
                
                try:
                    env = os.environ.copy()
                    env["PYTHONPATH"] = str(exp_dir)
                    if is_python:
                        subprocess.run([str(get_venv_python(venv)), str(script_path)], cwd=exp_dir, env=env)
                    else:
                        wrap = exp_dir / ".run.sh"
                        wrap.write_text(f"#!/bin/bash\nsource \"{venv}/bin/activate\"\nbash \"{script_path}\"\n")
                        wrap.chmod(0o755)
                        subprocess.run(["bash", str(wrap)], cwd=exp_dir, env=env)
                        wrap.unlink()
                except Exception as e:
                    p(f"  [-] Error: {e}", color=RD)
                
                p("\n  [+] Done.", color=GR)
                p("  Press Enter to return...", color=D); input()
            else: p("  Invalid option.", color=RD)

    else:
        p("  Invalid option.", color=RD)