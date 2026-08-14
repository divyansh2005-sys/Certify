from reportlab.lib.pagesizes import landscape, A4
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import os


def create_certificate(
    name,
    filename,
    event_name="College Event",
    description="for successfully participating in the event.",
    date="",
    coordinator="Event Coordinator",
    president="Club President"
):
    width, height = landscape(A4)

    pdf = canvas.Canvas(filename, pagesize=(width, height))

    # Background
    pdf.setFillColor(colors.white)
    pdf.rect(0, 0, width, height, fill=1, stroke=0)

    # Outer border
    pdf.setStrokeColor(colors.HexColor("#1f2937"))
    pdf.setLineWidth(4)
    pdf.rect(30, 30, width - 60, height - 60)

    # Inner border
    pdf.setLineWidth(1)
    pdf.rect(42, 42, width - 84, height - 84)

    # Certificate title
    pdf.setFillColor(colors.HexColor("#111827"))
    pdf.setFont("Helvetica-Bold", 32)

    title = "CERTIFICATE OF PARTICIPATION"
    title_width = pdf.stringWidth(title, "Helvetica-Bold", 32)

    pdf.drawString(
        (width - title_width) / 2,
        height - 120,
        title
    )

    # Event name
    pdf.setFont("Helvetica-Bold", 18)

    event_width = pdf.stringWidth(
        event_name,
        "Helvetica-Bold",
        18
    )

    pdf.drawString(
        (width - event_width) / 2,
        height - 155,
        event_name
    )

    # Subtitle
    pdf.setFont("Helvetica", 16)

    subtitle = "This certificate is proudly presented to"
    subtitle_width = pdf.stringWidth(
        subtitle,
        "Helvetica",
        16
    )

    pdf.drawString(
        (width - subtitle_width) / 2,
        height - 205,
        subtitle
    )

    # Participant name
    pdf.setFillColor(colors.HexColor("#111827"))
    pdf.setFont("Helvetica-Bold", 30)

    name_width = pdf.stringWidth(
        name,
        "Helvetica-Bold",
        30
    )

    pdf.drawString(
        (width - name_width) / 2,
        height - 270,
        name
    )

    # Description
    pdf.setFillColor(colors.HexColor("#4b5563"))
    pdf.setFont("Helvetica", 14)

    description_width = pdf.stringWidth(
        description,
        "Helvetica",
        14
    )

    pdf.drawString(
        (width - description_width) / 2,
        height - 315,
        description
    )

    # Date
    if date:
        pdf.setFont("Helvetica", 12)

        date_text = f"Date: {date}"
        date_width = pdf.stringWidth(
            date_text,
            "Helvetica",
            12
        )

        pdf.drawString(
            (width - date_width) / 2,
            height - 350,
            date_text
        )

    # Signature lines
    pdf.setStrokeColor(colors.HexColor("#6b7280"))
    pdf.setLineWidth(1)

    pdf.line(150, 100, 330, 100)
    pdf.line(width - 330, 100, width - 150, 100)

    # Signature names
    pdf.setFillColor(colors.HexColor("#374151"))
    pdf.setFont("Helvetica", 11)

    pdf.drawCentredString(
        240,
        80,
        coordinator
    )

    pdf.drawCentredString(
        width - 240,
        80,
        president
    )

    pdf.save()


def generate_certificates(
    names,
    event_name="College Event",
    description="for successfully participating in the event.",
    date="",
    coordinator="Event Coordinator",
    president="Club President"
):
    output_folder = "generated_certificates"

    os.makedirs(output_folder, exist_ok=True)

    for name in names:

        # Make the participant name safe for a filename
        safe_name = "".join(
            character
            for character in name
            if character.isalnum() or character in (" ", "_", "-")
        )

        safe_name = safe_name.strip().replace(" ", "_")

        filename = os.path.join(
            output_folder,
            f"{safe_name}_certificate.pdf"
        )

        create_certificate(
            name,
            filename,
            event_name,
            description,
            date,
            coordinator,
            president
        )

        print(f"Created: {filename}")


if __name__ == "__main__":

    participants = [
        "Rahul Sharma",
        "Priya Singh",
        "Aman Gupta",
        "Sneha Verma",
        "Riya Patel"
    ]

    generate_certificates(
        participants,
        event_name="Annual Tech Fest 2026",
        description="for successfully participating in the college technology event.",
        date="14 August 2026",
        coordinator="Event Coordinator",
        president="Club President"
    )

    print("All certificates generated successfully!")