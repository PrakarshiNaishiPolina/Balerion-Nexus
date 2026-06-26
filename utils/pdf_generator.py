from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet


def generate_report(data, text, filename):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    title = Paragraph(
        "NEXUS CRIME AI - Investigation Report",
        styles['Title']
    )

    story.append(title)
    story.append(Spacer(1, 20))

    fields = [

        ("FIR Number", data['fir_number']),
        ("Victim Name", data['victim_name']),
        ("Accused Name", data['accused_name']),
        ("Date", data['date']),
        ("Location", data['location']),
        ("Crime Type", data['crime_type']),
        ("Predicted Crime", data['predicted_crime']),
        ("Severity", data['severity'])

    ]

    for field, value in fields:

        p = Paragraph(
            f"<b>{field}:</b> {value}",
            styles['BodyText']
        )

        story.append(p)
        story.append(Spacer(1, 10))

    story.append(
        Paragraph(
            "<b>OCR Extracted Text</b>",
            styles['Heading2']
        )
    )

    story.append(
        Paragraph(
            text.replace("\n", "<br/>"),
            styles['BodyText']
        )
    )

    doc.build(story)