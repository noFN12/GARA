from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

def export_pdf(df):
    c = canvas.Canvas("Star_Research_Report.pdf", pagesize=A4)
    text = c.beginText(40, 800)

    text.textLine("Gaia Star Research Report")
    text.textLine("")
    text.textLine(f"Total stars: {len(df)}")
    text.textLine(f"Average temperature: {round(df['teff_gspphot'].mean(),1)} K")
    text.textLine("")

    counts = df["class"].value_counts()
    for cls in counts.index:
        text.textLine(f"Class {cls}: {counts[cls]} stars")

    c.drawText(text)
    c.save()
