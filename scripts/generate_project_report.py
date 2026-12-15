#!/usr/bin/env python3
"""Generate the 1-2 page internship project report PDF.

Run from the repository root after installing requirements-docs.txt:
    .venv/bin/pip install -r requirements-docs.txt
    .venv/bin/python scripts/generate_project_report.py
"""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    HRFlowable,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "submission" / "Electronics_Product_Catalog_Project_Report.pdf"

NAVY = colors.HexColor("#101A33")
PURPLE = colors.HexColor("#7157F6")
CYAN = colors.HexColor("#34DFD0")
INK = colors.HexColor("#172136")
MUTED = colors.HexColor("#64748B")
LINE = colors.HexColor("#E3E7EE")
PAPER = colors.HexColor("#F7F8FC")
GREEN = colors.HexColor("#1E8D71")


def paragraph(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(text, style)


def page_decor(canvas, document) -> None:
    canvas.saveState()
    width, height = A4
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 16 * mm, width, 16 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(colors.white)
    canvas.drawString(document.leftMargin, height - 10 * mm, "ELECTROHUB  /  ELECTRONICS PRODUCT CATALOG")
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(document.leftMargin, 10 * mm, "Python Full Stack Internship - Task PY-EC-005 - DAS-EC-005")
    canvas.drawRightString(width - document.rightMargin, 10 * mm, f"Page {document.page}")
    canvas.restoreState()


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    document = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=25 * mm,
        bottomMargin=18 * mm,
        title="Electronics Product Catalog - Project Report",
        author="Harsh Raj (DAS-EC-005)",
    )

    base = getSampleStyleSheet()
    title = ParagraphStyle(
        "ReportTitle",
        parent=base["Title"],
        fontName="Helvetica-Bold",
        fontSize=24,
        leading=27,
        textColor=NAVY,
        spaceAfter=5,
        alignment=TA_LEFT,
    )
    subtitle = ParagraphStyle(
        "Subtitle",
        parent=base["BodyText"],
        fontName="Helvetica",
        fontSize=9.4,
        leading=14,
        textColor=MUTED,
        spaceAfter=10,
    )
    section = ParagraphStyle(
        "Section",
        parent=base["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=12,
        leading=15,
        textColor=INK,
        spaceBefore=8,
        spaceAfter=4,
    )
    body = ParagraphStyle(
        "Body",
        parent=base["BodyText"],
        fontName="Helvetica",
        fontSize=8.6,
        leading=12.2,
        textColor=INK,
        spaceAfter=4,
    )
    small = ParagraphStyle(
        "Small",
        parent=body,
        fontSize=7.5,
        leading=10.2,
        textColor=MUTED,
    )
    chip = ParagraphStyle(
        "Chip",
        parent=body,
        fontName="Helvetica-Bold",
        fontSize=7.5,
        leading=10,
        textColor=NAVY,
        alignment=TA_CENTER,
    )
    stat_value = ParagraphStyle(
        "StatValue",
        parent=body,
        fontName="Helvetica-Bold",
        fontSize=17,
        leading=18,
        textColor=PURPLE,
        alignment=TA_CENTER,
    )
    stat_label = ParagraphStyle(
        "StatLabel",
        parent=body,
        fontSize=6.8,
        leading=9,
        textColor=MUTED,
        alignment=TA_CENTER,
    )

    story = [
        paragraph("Electronics Product Catalog", title),
        paragraph(
            "A Django and MySQL catalog for better electronics research, comparison, and price awareness.",
            subtitle,
        ),
    ]

    metadata = Table(
        [
            [paragraph("<b>Student</b><br/>Harsh Raj", body), paragraph("<b>Student code</b><br/>DAS-EC-005", body), paragraph("<b>Task ID</b><br/>PY-EC-005", body)],
            [paragraph("<b>Domain</b><br/>Python Full Stack", body), paragraph("<b>Framework</b><br/>Django 4.2 LTS", body), paragraph("<b>Database</b><br/>MySQL 8.x", body)],
        ],
        colWidths=[58 * mm, 58 * mm, 58 * mm],
    )
    metadata.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PAPER),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story += [metadata, Spacer(1, 8), HRFlowable(width="100%", thickness=1, color=LINE)]

    story += [
        paragraph("Objective", section),
        paragraph(
            "The project objective was to create a production-ready electronics catalog that goes beyond a basic product list. "
            "Visitors can inspect reliable technical specifications, compare multiple devices, follow price movement, save products, "
            "write authenticated reviews, and create target-price alerts.",
            body,
        ),
        paragraph("Technology Stack", section),
    ]

    chips = Table(
        [[paragraph("Python 3.12", chip), paragraph("Django 4.2", chip), paragraph("Django REST Framework", chip), paragraph("MySQL 8.x", chip)],
         [paragraph("Bootstrap 5", chip), paragraph("JavaScript + Chart.js", chip), paragraph("Docker + Gunicorn", chip), paragraph("Railway + WhiteNoise", chip)]],
        colWidths=[43.5 * mm] * 4,
    )
    chips.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEECFF")),
        ("GRID", (0, 0), (-1, -1), 3, colors.white),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [chips, Spacer(1, 6)]

    stats = Table(
        [[paragraph("56", stat_value), paragraph("8", stat_value), paragraph("10", stat_value), paragraph("9", stat_value)],
         [paragraph("seeded products", stat_label), paragraph("categories", stat_label), paragraph("brands", stat_label), paragraph("submission screenshots", stat_label)]],
        colWidths=[43.5 * mm] * 4,
    )
    stats.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("TOPPADDING", (0, 0), (-1, 0), 8),
        ("BOTTOMPADDING", (0, -1), (-1, -1), 8),
    ]))
    story += [stats]

    story += [paragraph("Features Implemented", section)]
    feature_rows = [
        [paragraph("<b>Catalog and discovery</b><br/>Product cards, categories, brands, search, sorting, pagination, price range, and specification filtering.", body),
         paragraph("<b>Product research</b><br/>Detailed specifications, stock, discounts, related products, ratings, and Chart.js price-history visualization.", body)],
        [paragraph("<b>Side-by-side comparison</b><br/>Session-backed comparison of up to four products with highlighted specification differences.", body),
         paragraph("<b>Customer features</b><br/>Registration/login, one review per product/user, automatic rating totals, wishlist, and target-price alerts.", body)],
        [paragraph("<b>Admin and API</b><br/>Django admin CRUD for all models plus a read-only REST API at <font color='#7157F6'>/api/products/</font>.", body),
         paragraph("<b>Production readiness</b><br/>Migrations, MySQL dump, tests, Docker, static-file handling, Gunicorn, and Railway deployment documentation.", body)],
    ]
    features = Table(feature_rows, colWidths=[87 * mm, 87 * mm])
    features.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PAPER),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story += [features, PageBreak()]

    story += [paragraph("Database Design", section)]
    database_table = Table(
        [
            [paragraph("<b>Core catalog</b>", body), paragraph("Category, Brand, Product", body), paragraph("Organizes all catalog records, prices, discounts, stock, and availability.", small)],
            [paragraph("<b>Product detail</b>", body), paragraph("ProductSpecification, ProductImage, PriceHistory", body), paragraph("Stores normalized specifications, optional images, and each price movement.", small)],
            [paragraph("<b>User activity</b>", body), paragraph("Review, Wishlist, PriceAlert", body), paragraph("Connects authenticated users to feedback, saved products, and alert targets.", small)],
        ],
        colWidths=[33 * mm, 61 * mm, 80 * mm],
    )
    database_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [database_table]

    story += [paragraph("Verification Snapshot", section)]
    verification = Table(
        [
            [paragraph("<b>Database</b><br/><font color='#1E8D71'>Verified</font>", body), paragraph("MySQL migrations applied; 56 products, 8 categories, 10 brands, and price-history records seeded.", small)],
            [paragraph("<b>Application</b><br/><font color='#1E8D71'>Verified</font>", body), paragraph("Catalog, filters, responsive view, product detail, comparison, reviews, wishlist, alerts, admin, and API smoke-tested.", small)],
            [paragraph("<b>Quality</b><br/><font color='#1E8D71'>11 tests passing</font>", body), paragraph("Model, view, authentication, comparison, and REST endpoint coverage executed with Django's test runner.", small)],
            [paragraph("<b>Deployment</b><br/><font color='#1E8D71'>Live</font>", body), paragraph("Published on Railway with Docker, Gunicorn, WhiteNoise, Railway MySQL, a health endpoint, and static-file handling.", small)],
        ],
        colWidths=[43 * mm, 131 * mm],
    )
    verification.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PAPER),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story += [verification]

    story += [
        paragraph("Testing, Deployment, and Learning Outcomes", section),
        paragraph(
            "Automated Django tests verify product pricing/history, rating updates, uniqueness constraints, filtering, comparison, "
            "authentication, signed-in workflows, and the REST API. The local setup uses an isolated MySQL 8.4 instance. For production, "
            "Docker builds static assets and starts Django through Gunicorn on Railway with a Railway MySQL service. The live application is published at "
            "<font color='#7157F6'>web-production-007015af.up.railway.app</font>. The work strengthened "
            "practical understanding of Django models, ORM relationships, migrations, MySQL, authentication, signals, responsive design, "
            "REST APIs, testing, Git/GitHub workflows, and cloud deployment.",
            body,
        ),
        paragraph("Delivery Flow", section),
        Table(
            [[paragraph("<b>1. Model</b><br/>Django ORM + MySQL", small), paragraph("<b>2. Build</b><br/>Responsive catalog UI", small), paragraph("<b>3. Validate</b><br/>Automated + browser tests", small), paragraph("<b>4. Deploy</b><br/>Railway + MySQL", small)]],
            colWidths=[43.5 * mm] * 4,
            style=TableStyle([
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#EEECFF")),
                ("GRID", (0, 0), (-1, -1), 3, colors.white),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 8),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
            ]),
        ),
        Spacer(1, 5),
        KeepTogether([
            Table(
                [[paragraph("Repository evidence", body), paragraph("database.sql, migrations, tests, Dockerfile, nine labelled screenshots, and complete setup/deployment documentation.", small)]],
                colWidths=[42 * mm, 132 * mm],
                style=TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#E7FBF6")),
                    ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#BCEBDD")),
                    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 8),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                    ("TOPPADDING", (0, 0), (-1, -1), 7),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ]),
            )
        ]),
    ]

    document.build(story, onFirstPage=page_decor, onLaterPages=page_decor)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
