from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
import os

def export_research_pdf(df, anomalies, plot_dir="."):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate("research_paper.pdf", pagesize=A4)
    story = []

    story.append(Paragraph(
        "Stellar Population Analysis Using Gaia DR3 and Machine Learning",
        styles["Title"]
    ))

    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "<b>Author:</b> Master Atiwit Hakoomklung<br/>"
        "Ratwinit Bangkaeo School",
        styles["Normal"]
    ))

    story.append(Spacer(1, 20))
    story.append(Paragraph("<b>Abstract</b>", styles["Heading2"]))
    story.append(Paragraph(
        "We analyze stellar populations using Gaia DR3 data. "
        "Physical parameters including luminosity and stellar radius "
        "were derived from parallax and effective temperature. "
        "Unsupervised machine learning (KMeans) was applied to identify "
        "stellar evolutionary groups.",
        styles["Normal"]
    ))

    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>Machine Learning Results</b>", styles["Heading2"]))
    story.append(Paragraph(
        f"The ML model identified {df['cluster'].nunique()} stellar groups. "
        "These clusters correspond to major regions of the "
        "Hertzsprung–Russell diagram.",
        styles["Normal"]
    ))

    story.append(Spacer(1, 10))

    hr_path = os.path.join(plot_dir, "hr_diagram.png")
    if os.path.exists(hr_path):
        story.append(Image(hr_path, width=400, height=300))

    ml_path = os.path.join(plot_dir, "hr_ml_clusters.png")
    if os.path.exists(ml_path):
        story.append(Spacer(1, 10))
        story.append(Image(ml_path, width=400, height=300))

    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>Anomaly Detection</b>", styles["Heading2"]))
    story.append(Paragraph(
        f"{len(anomalies)} anomalous stars were detected, representing "
        "objects with extreme physical properties.",
        styles["Normal"]
    ))

    story.append(Spacer(1, 15))
    story.append(Paragraph("<b>References</b>", styles["Heading2"]))
    story.append(Paragraph(
        "Gaia Collaboration (2023). Gaia Data Release 3. Astronomy & Astrophysics.<br/>"
        "Pedregosa et al. (2011). Scikit-learn: Machine Learning in Python.",
        styles["Normal"]
    ))

    doc.build(story)
