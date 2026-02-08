def show_statistics(df):
    print("\n📊 Dataset Statistics")
    print(f"⭐ Total stars: {len(df)}")
    print(f"🌡️ Temperature (K): min={df['teff_gspphot'].min():.0f}, "
          f"mean={df['teff_gspphot'].mean():.0f}, "
          f"max={df['teff_gspphot'].max():.0f}")

    print(f"📏 Parallax (mas): mean={df['parallax'].mean():.2f}")
    print(f"☀ Luminosity: mean={df['luminosity'].mean():.2f}")
