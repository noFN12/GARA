import numpy as np

def compute_physical_properties(df):
    df = df.copy()

    df = df[df["parallax"] > 0]

    distance_pc = 1000 / df["parallax"]
    absolute_mag = df["phot_g_mean_mag"] - 5 * np.log10(distance_pc) + 5

    df["luminosity"] = 10 ** ((4.83 - absolute_mag) / 2.5)

    df["radius"] = (df["luminosity"] ** 0.5) * (5778 / df["teff_gspphot"]) ** 2

    return df
