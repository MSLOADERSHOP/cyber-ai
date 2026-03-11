import os
import time
import subprocess
import json
import pyfiglet
from rich.console import Console
from rich.panel import Panel
from rich.align import Align
from rich.live import Live
from rich import box

console = Console()

MEMORY_FILE = "bilal_memory.json"


# ======================
# CLEAR
# ======================

def clear():
    os.system("clear")


# ======================
# MEMORY
# ======================

def load_memory():
    if not os.path.exists(MEMORY_FILE):
        return []
    with open(MEMORY_FILE,"r") as f:
        return json.load(f)

def save_memory(mem):
    with open(MEMORY_FILE,"w") as f:
        json.dump(mem,f)

memory = load_memory()


# ======================
# PASHTO / ARABIC FIX
# ======================

def pashto_fix(text):
    try:
        reshaped = arabic_reshaper.reshape(text)
        bidi_text = get_display(reshaped)
        return bidi_text
    except:
        return text


# ======================
# BANNER
# ======================

def banner():

    clear()

    title = pyfiglet.figlet_format("BILAL AI", font="slant")

    console.print(
        Panel(
            Align.center(f"[bold bright_cyan]{title}[/bold bright_cyan]\n[bright_green]CYBER INTELLIGENCE SYSTEM[/bright_green]"),
            border_style="bright_green",
            box=box.DOUBLE_EDGE
        )
    )


# ======================
# USER BUBBLE
# ======================

def user_bubble(msg):

    msg = pashto_fix(msg)

    console.print(
        Align.right(
            Panel(
                msg,
                title="[bold cyan]YOU",
                border_style="cyan",
                box=box.ROUNDED
            )
        )
    )


# ======================
# AI BUBBLE
# ======================

def ai_bubble(msg):

    msg = pashto_fix(msg)

    console.print(
        Align.left(
            Panel(
                msg,
                title="[bold bright_green]⚡ BILAL AI",
                border_style="bright_green",
                box=box.ROUNDED
            )
        )
    )


# ======================
# TYPING ANIMATION
# ======================

def typing():

    frames = [
        "BILAL AI thinking.",
        "BILAL AI thinking..",
        "BILAL AI thinking...",
        "BILAL AI thinking...."
    ]

    with Live("", refresh_per_second=4) as live:

        for i in range(6):
            live.update(f"[green]{frames[i % len(frames)]}[/green]")
            time.sleep(0.25)


# ======================
# CLEAN TGPT OUTPUT
# ======================

def clean_output(text):

    lines = text.splitlines()
    clean = []

    for l in lines:
        if "Loading" in l:
            continue
        clean.append(l)

    return "\n".join(clean)


# ======================
# USERNAME SEARCH
# ======================

def username_search():

    username = input("Username ➜ ")

    console.print("\n[green]Scanning 400+ websites...[/green]\n")

    sherlock_path = os.path.join(os.getcwd(),"sherlock","sherlock.py")

    if not os.path.exists(sherlock_path):

        console.print("[red]Sherlock not installed[/red]")
        console.print("Run:")
        console.print("git clone https://github.com/sherlock-project/sherlock")

        return

    os.system(f"python {sherlock_path} {username}")


# ======================
# FILE MANAGER
# ======================

def file_manager():

    console.print("""
/files list
/files read
/files delete
""")

    cmd = input("Files ➜ ")

    if cmd == "list":
        os.system("ls")

    elif cmd == "read":
        f = input("File ➜ ")
        os.system(f"cat {f}")

    elif cmd == "delete":
        f = input("Delete ➜ ")
        os.remove(f)


# ======================
# AI CODER
# ======================

def ai_code():

    prompt = input("Describe code ➜ ")

    r = subprocess.run(
        ["tgpt",f"write python code: {prompt}"],
        capture_output=True,
        text=True
    )

    code = clean_output(r.stdout)

    with open("ai_generated.py","w") as f:
        f.write(code)

    console.print("[green]Saved as ai_generated.py[/green]")


# ======================
# MEMORY VIEW
# ======================

def show_memory():

    console.print(
        Panel(
            "BILAL AI MEMORY LOG",
            border_style="green",
            box=box.DOUBLE
        )
    )

    for m in memory:

        if "user" in m:
            console.print(f"[cyan]YOU:[/cyan] {m['user']}")

        if "ai" in m:
            console.print(f"[green]AI:[/green] {m['ai']}")


# ======================
# AI CHAT
# ======================

def ai_chat():

    banner()

    console.print(
        Panel(
"""COMMANDS

/user   → username search
/files  → file manager
/code   → AI coding
/memory → memory log
exit    → return menu
""",
        border_style="bright_green",
        box=box.DOUBLE
        )
    )

    while True:

        user = input("\nYou ➜ ")

        if user.lower() == "exit":
            clear()
            break


        if user.startswith("/user"):
            username_search()
            continue

        if user.startswith("/files"):
            file_manager()
            continue

        if user.startswith("/code"):
            ai_code()
            continue

        if user.startswith("/memory"):
            show_memory()
            continue


        user_bubble(user)

        memory.append({"user":user})
        save_memory(memory)

        typing()

        try:

            result = subprocess.run(
                ["tgpt",user],
                capture_output=True,
                text=True
            )

            answer = clean_output(result.stdout)

        except:
            answer = "AI connection error."

        ai_bubble(answer)

        memory.append({"ai":answer})
        save_memory(memory)
