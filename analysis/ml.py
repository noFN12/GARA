from sklearn.cluster import KMeans

def run_ml_clustering(df):
    if "luminosity" not in df.columns or "radius" not in df.columns:
        raise RuntimeError(
            "ML requires physical properties. Run compute_physical_properties(df) first."
        )

    features = df[["teff_gspphot", "luminosity", "radius"]].dropna()

    model = KMeans(n_clusters=3, random_state=42)
    labels = model.fit_predict(features)

    df.loc[features.index, "cluster"] = labels
    return df
