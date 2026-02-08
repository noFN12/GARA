from astroquery.gaia import Gaia
import pandas as pd

def fetch_gaia_data(limit=5000):
    query = f"""
    SELECT TOP {limit}
        bp_rp,
        teff_gspphot,
        parallax,
        phot_g_mean_mag
    FROM gaiadr3.gaia_source
    WHERE teff_gspphot IS NOT NULL
      AND bp_rp IS NOT NULL
      AND parallax > 0
      AND phot_g_mean_mag IS NOT NULL
    """

    job = Gaia.launch_job(query)
    results = job.get_results()

    df = results.to_pandas()
    df = df.dropna()
    
    # DEBUG: Print column names
    print("Available columns:", df.columns.tolist())
    
    return df