from rich.console import Console
from rich.panel import Panel
import readchar

console = Console()

options = [
    "🚀 Quick Start (recommended)",
    "📡 Fetch Gaia data",
    "📂 Load CSV",
    "📊 Show statistics",
    "📈 Plot graph",
    "❌ Exit"
]

def menu():
    idx = 0

    while True:
        console.clear()

        console.print(
            Panel(
                "🌌 [bold cyan]Gaia Astronomy Research App[/bold cyan] 🌌",
                border_style="cyan"
            )
        )

        for i, opt in enumerate(options):
            prefix = "➤ " if i == idx else "  "
            style = "bold yellow" if i == idx else "white"
            console.print(prefix + opt, style=style)

        key = readchar.readkey()

        if key == readchar.key.UP:
            idx = (idx - 1) % len(options)

        elif key == readchar.key.DOWN:
            idx = (idx + 1) % len(options)

        elif key == readchar.key.ENTER:
            return options[idx]
