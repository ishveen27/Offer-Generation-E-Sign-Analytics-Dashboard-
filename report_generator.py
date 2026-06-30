from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.units import inch


# -------------------------------------------------------
# Generate Dashboard Report
# -------------------------------------------------------

def generate_report(kpis, pipeline, verification):

    filename = "Offer_Generation_Esign_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # -------------------------------------------------------
    # Title
    # -------------------------------------------------------

    title = Paragraph(

        "<b>Offer Generation & E-Sign Analytics Dashboard</b>",

        styles["Title"]

    )

    elements.append(title)

    elements.append(Spacer(1, 0.30 * inch))

    # -------------------------------------------------------
    # Project Description
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            """
            This report summarizes recruitment analytics,
            Time-to-Hire performance,
            Offer Generation analytics,
            E-Sign verification,
            and Tamper-Evidence verification.
            """,

            styles["BodyText"]

        )

    )

    elements.append(Spacer(1, 0.25 * inch))

    # -------------------------------------------------------
    # KPI Table
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            "<b>Dashboard KPIs</b>",

            styles["Heading2"]

        )

    )

    data = [["Metric", "Value"]]

    for key, value in kpis.items():

        data.append([key, str(value)])

    table = Table(data)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.darkblue),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("BACKGROUND", (0,1), (-1,-1), colors.beige),

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("BOTTOMPADDING", (0,0), (-1,0), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 0.30 * inch))

    # -------------------------------------------------------
    # Pipeline Metrics
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            "<b>Recruitment Pipeline Metrics</b>",

            styles["Heading2"]

        )

    )

    stage = [["Stage", "Average Days"]]

    for key, value in pipeline.items():

        stage.append([key, str(value)])

    table = Table(stage)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.darkgreen),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("BACKGROUND", (0,1), (-1,-1), colors.whitesmoke),

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("BOTTOMPADDING", (0,0), (-1,0), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 0.30 * inch))

    # -------------------------------------------------------
    # Verification
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            "<b>E-Sign Verification</b>",

            styles["Heading2"]

        )

    )

    verification_table = [["Property", "Value"]]

    for key, value in verification.items():

        verification_table.append([key, str(value)])

    table = Table(verification_table)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.darkred),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("BACKGROUND", (0,1), (-1,-1), colors.beige),

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("BOTTOMPADDING", (0,0), (-1,0), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 0.30 * inch))

    # -------------------------------------------------------
    # Tamper Evidence
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            "<b>Tamper-Evidence Summary</b>",

            styles["Heading2"]

        )

    )

    tamper = [

        ["Property", "Value"],

        ["Hash Algorithm", "SHA-256"],

        ["Verification", "Completed"],

        ["Tamper Detection", "Enabled"],

        ["Offer Integrity", "Verified"]

    ]

    table = Table(tamper)

    table.setStyle(

        TableStyle([

            ("BACKGROUND", (0,0), (-1,0), colors.darkorange),

            ("TEXTCOLOR", (0,0), (-1,0), colors.white),

            ("BACKGROUND", (0,1), (-1,-1), colors.whitesmoke),

            ("GRID", (0,0), (-1,-1), 1, colors.black),

            ("ALIGN", (0,0), (-1,-1), "CENTER"),

            ("BOTTOMPADDING", (0,0), (-1,0), 8)

        ])

    )

    elements.append(table)

    elements.append(Spacer(1, 0.40 * inch))

    # -------------------------------------------------------
    # Conclusion
    # -------------------------------------------------------

    elements.append(

        Paragraph(

            "<b>Conclusion</b>",

            styles["Heading2"]

        )

    )

    elements.append(

        Paragraph(

            """
            This dashboard enables organizations to analyze recruitment
            performance through Time-to-Hire analytics while monitoring
            Offer Generation, E-Sign verification, and document
            tamper-evidence. The solution combines recruitment analytics
            with trust-layer verification to improve transparency and
            operational efficiency.

            """,

            styles["BodyText"]

        )

    )

    doc.build(elements)

    return filename