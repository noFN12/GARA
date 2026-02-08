from sklearn.ensemble import IsolationForest

def detect_anomalies(df):
    features = df[["teff_gspphot", "luminosity", "radius"]].dropna()

    model = IsolationForest(contamination=0.01, random_state=42)
    flags = model.fit_predict(features)

    anomalies = features[flags == -1]
    return anomalies
