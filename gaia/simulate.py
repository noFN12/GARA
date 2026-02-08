import numpy as np
import pandas as pd

def simulate_stars(n=100000):
    temps = np.random.normal(5500, 2000, n)
    colors = np.clip(np.random.normal(1.0, 0.5, n), -0.5, 4)
    parallax = np.abs(np.random.normal(5, 2, n))
    
    # Add apparent magnitude (typical range 5-15 for visible stars)
    phot_g_mean_mag = np.random.normal(10, 2, n)

    df = pd.DataFrame({
        "teff_gspphot": temps,
        "bp_rp": colors,
        "parallax": parallax,
        "phot_g_mean_mag": phot_g_mean_mag
    })

    return df