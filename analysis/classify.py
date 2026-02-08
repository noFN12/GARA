def classify_stars(df):
    classes = []

    for _, row in df.iterrows():
        t = row["teff_gspphot"]
        color = row["bp_rp"]

        if t > 8000 and color < 0.5:
            classes.append("White Dwarf")
        elif t < 5000 and color > 1.5:
            classes.append("Red Giant")
        else:
            classes.append("Main Sequence")

    df["stellar_class"] = classes
    return df
