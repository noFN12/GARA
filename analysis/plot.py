import matplotlib.pyplot as plt

def plot_hr(df, save_path="hr_diagram.png", show=True):
    plt.figure(figsize=(8, 6))

    plt.scatter(
        df["bp_rp"],
        df["teff_gspphot"],
        s=5,
        alpha=0.6
    )

    plt.gca().invert_yaxis()
    plt.xlabel("BP − RP Color")
    plt.ylabel("Effective Temperature (K)")
    plt.title("Hertzsprung–Russell Diagram")

    plt.savefig(save_path, dpi=300, bbox_inches="tight")

    if show:
        plt.show()   # 👈 THIS opens Figure 1

    plt.close()
