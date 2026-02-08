import nbformat as nbf

def export_notebook(csv_path):
    nb = nbf.v4.new_notebook()

    nb.cells = [

        nbf.v4.new_markdown_cell("# Gaia Stellar Analysis\n"),

        nbf.v4.new_code_cell(
            "import pandas as pd\n"
            "import matplotlib.pyplot as plt\n"
            "df = pd.read_csv('" + csv_path + "')\n"
            "df.head()"
        ),

        nbf.v4.new_code_cell(
            "df.describe()"
        ),

        nbf.v4.new_code_cell(
            "plt.scatter(df['bp_rp'], df['teff_gspphot'], s=1)\n"
            "plt.gca().invert_yaxis()\n"
            "plt.xlabel('Color (BP-RP)')\n"
            "plt.ylabel('Temperature (K)')\n"
            "plt.title('Hertzsprung–Russell Diagram')\n"
            "plt.show()"
        ),

        nbf.v4.new_markdown_cell(
            "## Spectral Class Distribution"
        ),

        nbf.v4.new_code_cell(
            "df['class'].value_counts()"
        )
    ]

    with open("Analysis_Notebook.ipynb", "w", encoding="utf-8") as f:
        nbf.write(nb, f)
