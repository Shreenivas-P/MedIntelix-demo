from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle

from config import GENERATED_REPORTS_DIR
from modules.safety_validator import MEDICAL_DISCLAIMER


def generate_report_pdf(filename, extracted_text, analysis_content, medical_values):
    safe_name = "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in Path(filename).stem)
    output_path = GENERATED_REPORTS_DIR / f"{safe_name}_summary.pdf"
    document = SimpleDocTemplate(str(output_path), pagesize=A4)
    styles = getSampleStyleSheet()
    story = [
        Paragraph("MediExplain AI - Medical Report Summary", styles["Title"]),
        Spacer(1, 12),
        Paragraph(f"<b>Source:</b> {filename}", styles["Normal"]),
        Spacer(1, 12),
        Paragraph("AI-generated Analysis", styles["Heading2"]),
    ]
    for line in analysis_content.splitlines():
        if line.strip():
            story.append(Paragraph(line.replace("&", "&amp;"), styles["BodyText"]))
        else:
            story.append(Spacer(1, 6))

    if medical_values:
        story.append(Spacer(1, 12))
        story.append(Paragraph("Structured Medical Values", styles["Heading2"]))
        data = [["Test", "Result", "Unit", "Reference Range", "Status"]]
        for value in medical_values:
            data.append([
                str(value.get("test_name") or ""),
                str(value.get("result") or ""),
                str(value.get("unit") or ""),
                str(value.get("reference_range") or ""),
                str(value.get("status") or ""),
            ])
        table = Table(data, repeatRows=1, colWidths=[95, 55, 55, 85, 155])
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DDEFF7")),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
        ]))
        story.append(table)

    story.append(Spacer(1, 16))
    story.append(Paragraph("Disclaimer", styles["Heading2"]))
    story.append(Paragraph(MEDICAL_DISCLAIMER, styles["Normal"]))
    document.build(story)
    return output_path
