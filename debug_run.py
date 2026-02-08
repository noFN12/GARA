import sys
import traceback
import importlib
import os
from datetime import datetime

LOG_FILE = "debug.log"

def log(msg):
    print(msg)
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(msg + "\n")

def check_import(pkg):
    try:
        importlib.import_module(pkg)
        log(f"✅ {pkg} OK")
    except Exception as e:
        log(f"❌ {pkg} FAILED: {e}")

def run_debug():
    log("===================================")
    log("🔧 DEBUG RUN START")
    log(f"Time: {datetime.now()}")
    log(f"Python: {sys.version}")
    log(f"Working dir: {os.getcwd()}")
    log("===================================\n")

    log("📦 Checking dependencies...")
    for pkg in [
        "pandas",
        "numpy",
        "matplotlib",
        "astroquery",
        "reportlab",
        "nbformat",
        "sklearn"
    ]:
        check_import(pkg)

    log("\n📂 Checking project files...")
    for path in [
        "main.py",
        "data/gaia_stars.csv",
        "analysis",
        "gaia",
        "app"
    ]:
        if os.path.exists(path):
            log(f"✅ Found {path}")
        else:
            log(f"⚠️ Missing {path}")

    log("\n🧪 Running pipeline test...")
    try:
        from gaia.fetch import fetch_gaia
        from gaia.simulate import simulate_stars
        from analysis.compute import add_classes
        from analysis.physics import add_luminosity, add_radius

        try:
            log("🌍 Testing Gaia fetch...")
            df = fetch_gaia()
            log("✅ Gaia fetch OK")
        except Exception as e:
            log(f"⚠️ Gaia failed: {e}")
            log("🌌 Using simulation")
            df = simulate_stars(1000)

        df = add_classes(df)
        df = add_luminosity(df)
        df = add_radius(df)

        log(f"✅ Pipeline OK — stars processed: {len(df)}")

    except Exception:
        log("❌ PIPELINE CRASH")
        log(traceback.format_exc())

    log("\n🔚 DEBUG RUN END")
    log("===================================\n")

if __name__ == "__main__":
    run_debug()
    input("\nPress Enter to exit...")
