def evolutionary_stage(df):
    def classify(row):
        if row["luminosity"] > 100 and row["teff_gspphot"] < 5000:
            return "Red Giant"
        if row["teff_gspphot"] > 8000:
            return "Hot Star"
        if row["luminosity"] < 0.1:
            return "Dwarf"
        return "Main Sequence"

    df["evolution_stage"] = df.apply(classify, axis=1)
    return df
