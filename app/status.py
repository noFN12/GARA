from rich.console import Console
import time

console = Console()

def run_status(message, seconds=1):
    with console.status(f"[bold green]{message}", spinner="dots"):
        time.sleep(seconds)
