import numpy as np

def compute_physics(df):
    df = df.copy()

    df = df[df["parallax"] > 0]
    distance_pc = 1000 / df["parallax"]

    df["abs_mag"] = df["phot_g_mean_mag"] - 5 * np.log10(distance_pc) + 5
    df["luminosity"] = 10 ** ((4.83 - df["abs_mag"]) / 2.5)

    df = df[df["teff_gspphot"] > 0]
    df["radius"] = (df["luminosity"] ** 0.5) * (5778 / df["teff_gspphot"]) ** 2

    return df
