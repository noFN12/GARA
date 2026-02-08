from rich.console import Console
from rich.panel import Panel
import readchar
import pandas as pd
import os
import sys

from gaia.fetch import fetch_gaia_data
from analysis.compute import compute_physical_properties
from analysis.ml import run_ml_clustering
from analysis.anomaly import detect_anomalies
from analysis.plot import plot_hr
from analysis.paper import export_research_pdf

from app.status import run_status as status

console = Console()

options = [
    "🚀 Quick Start (recommended)",
    "Fetch Gaia data",
    "Load CSV",
    "Show statistics",
    "Plot HR diagram",
    "Export research paper",
    "Exit"
]

DATA_PATH = "data/gaia_stars.csv"
PLOT_PATH = "hr_diagram.png"

df = None
anomalies = None


def menu():
    idx = 0
    while True:
        console.clear()
        console.print(Panel("🌌 Gaia Astronomy Research App 🌌", style="bold cyan"))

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
            return idx


def summary_popup():
    console.clear()

    summary = f"""
🌟 Gaia Research Summary 🌟

⭐ Stars analyzed : {len(df):,}
🌡 Avg temperature : {df['teff_gspphot'].mean():.0f} K
💡 Avg luminosity : {df['luminosity'].mean():.2f} L☉
📏 Avg radius : {df['radius'].mean():.2f} R☉
🧠 ML clusters : {df['cluster'].nunique()}

📁 HR diagram : {PLOT_PATH}
📄 Research paper : research_paper.pdf
"""

    console.print(
        Panel(summary, title="✅ Analysis Complete", style="bold green")
    )

    input("\nPress Enter to exit...")
    sys.exit(0)


def quick_start():
    global df, anomalies

    status("Fetching Gaia data")
    df = fetch_gaia_data()

    status("Computing stellar physics")
    df = compute_physical_properties(df)

    status("Running ML clustering")
    df = run_ml_clustering(df)

    status("Detecting anomalies")
    anomalies = detect_anomalies(df)

    status("Plotting HR diagram")
    plot_hr(df, show=True)

    status("Exporting research paper")
    export_research_pdf(df, anomalies)

    summary_popup()


def fetch_data_menu():
    global df

    status("Fetching Gaia DR3 data")
    df = fetch_gaia_data()

    os.makedirs("data", exist_ok=True)
    df.to_csv(DATA_PATH, index=False)

    console.print("✅ Data fetched and saved", style="green")
    input("\nPress Enter to continue...")


def load_csv():
    global df

    if not os.path.exists(DATA_PATH):
        console.print("❌ No CSV found", style="red")
        input("\nPress Enter to continue...")
        return

    df = pd.read_csv(DATA_PATH)
    console.print("✅ CSV loaded", style="green")
    input("\nPress Enter to continue...")


def show_stats():
    if df is None:
        console.print("❌ No data loaded", style="red")
        input("\nPress Enter to continue...")
        return

    console.print(f"⭐ Stars analyzed: {len(df):,}")
    console.print(f"🌡 Avg temperature: {df['teff_gspphot'].mean():.0f} K")
    console.print(f"💡 Avg luminosity: {df['luminosity'].mean():.2f} L☉")
    console.print(f"📏 Avg radius: {df['radius'].mean():.2f} R☉")
    console.print(f"🧠 ML clusters: {df['cluster'].nunique()}")
    input("\nPress Enter to continue...")


def plot_hr_menu():
    if df is None:
        console.print("❌ No data loaded", style="red")
        input("\nPress Enter to continue...")
        return

    plot_hr(df, show=True)
    input("\nPress Enter to continue...")


def export_paper():
    global anomalies

    if df is None:
        console.print("❌ No data loaded", style="red")
        input("\nPress Enter to continue...")
        return

    if anomalies is None:
        anomalies = detect_anomalies(df)

    export_research_pdf(df, anomalies)
    console.print("✅ Research paper exported", style="green")
    input("\nPress Enter to continue...")


def main():
    while True:
        choice = menu()

        if choice == 0:
            quick_start()
        elif choice == 1:
            fetch_data_menu()
        elif choice == 2:
            load_csv()
        elif choice == 3:
            show_stats()
        elif choice == 4:
            plot_hr_menu()
        elif choice == 5:
            export_paper()
        elif choice == 6:
            console.print("\n👋 Goodbye!", style="bold cyan")
            break


if __name__ == "__main__":
    main()
