
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from pathlib import Path


def generate_pdf(score, strength, risk_level, entropy, common_status, patterns, suggestions):
    output_folder = Path(__file__).parent
    file_path = output_folder / "password_security_report.pdf"

    pdf = canvas.Canvas(str(file_path), pagesize=A4)
    width, height = A4

    y = height - 60

    pdf.setTitle("Password Security Report")
    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(50, y, "Password Security Report")

    y -= 45
    pdf.setFont("Helvetica", 12)

    details = [
        f"Score: {score}/100",
        f"Strength: {strength}",
        f"Risk Level: {risk_level}",
        f"Entropy Estimate: {entropy} bits",
        f"Common Password Check: {common_status}",
    ]

    for item in details:
        pdf.drawString(50, y, item)
        y -= 25

    y -= 10
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Pattern Detection")

    y -= 25
    pdf.setFont("Helvetica", 11)

    for item in patterns:
        pdf.drawString(60, y, "- " + str(item)[:90])
        y -= 20

    y -= 10
    pdf.setFont("Helvetica-Bold", 14)
    pdf.drawString(50, y, "Suggestions")

    y -= 25
    pdf.setFont("Helvetica", 11)

    for item in suggestions:
        if y < 60:
            pdf.showPage()
            y = height - 60
            pdf.setFont("Helvetica", 11)

        pdf.drawString(60, y, "- " + str(item)[:90])
        y -= 20

    pdf.save()
    return file_path
