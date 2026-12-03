"""
REXUMA AI - Downloadable Report Generator
Team: NEXORYTH
Tagline: From Resume to Opportunity.

Generates both comprehensive plain-text (.txt) and publication-quality PDF (.pdf) reports
summarizing resume-job matching metrics, skill breakdowns, recommendations, and methodologies.
"""

import io
from datetime import datetime
from typing import Dict, Any

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    REPORTLAB_AVAILABLE = True
except ImportError:
    REPORTLAB_AVAILABLE = False


def generate_txt_report(analysis: Dict[str, Any], filename: str = "Resume.pdf") -> str:
    """
    Generates a structured, clean plain-text report.
    """
    profile = analysis["candidate_profile"]
    jd = analysis["jd_analysis"]
    date_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    coverage_str = (
        f"{analysis['skill_coverage_score']:.1f}%"
        if analysis["skill_coverage_score"] is not None
        else "N/A (No JD skills identified)"
    )

    report_lines = [
        "=" * 76,
        "                      REXUMA AI - ANALYSIS REPORT",
        "                Product by NEXORYTH | From Resume to Opportunity",
        "=" * 76,
        f"Generated At      : {date_str}",
        f"Resume File       : {filename}",
        f"Candidate Name    : {profile.get('candidate_name', 'Not Detected')}",
        f"Candidate Email   : {profile.get('email', 'Not Detected')}",
        f"Candidate Phone   : {profile.get('phone', 'Not Detected')}",
        "-" * 76,
        "1. COMPATIBILITY SUMMARY",
        "-" * 76,
        f"Overall Match Score  : {analysis['overall_match_score']:.1f} / 100",
        f"Skill Coverage Score : {coverage_str}",
        f"Text Similarity Score: {analysis['text_similarity_score']:.1f}%",
        f"Formula              : Overall = (0.70 x Skill Coverage) + (0.30 x Text Similarity)",
        f"Scoring Explanation  : {analysis.get('score_explanation', '')}",
        "",
        "-" * 76,
        "2. SKILL GAP ANALYSIS",
        "-" * 76,
        f"Total Required Skills in Job : {analysis['total_required_skills']}",
        f"Matched Skills ({len(analysis['matched_skills'])})         : {', '.join(analysis['matched_skills']) if analysis['matched_skills'] else 'None'}",
        f"Missing Skills ({len(analysis['missing_skills'])})         : {', '.join(analysis['missing_skills']) if analysis['missing_skills'] else 'None'}",
        f"Additional Resume Skills    : {', '.join(analysis['additional_skills']) if analysis['additional_skills'] else 'None'}",
        "",
        "-" * 76,
        "3. EXTRACTED QUALIFICATIONS & PROFILE",
        "-" * 76,
    ]

    education_items = profile.get("education", [])
    if education_items:
        report_lines.append("Detected Education:")
        for edu in education_items:
            report_lines.append(f"  • {edu['degree']} in {edu['field']} (Year: {edu['year']})")
    else:
        report_lines.append("Detected Education: None explicitly identified")

    certs = profile.get("certifications", [])
    if certs:
        report_lines.append("\nDetected Certifications:")
        for c in certs:
            report_lines.append(f"  • {c}")
    else:
        report_lines.append("\nDetected Certifications: None explicitly identified")

    report_lines.extend([
        "",
        "-" * 76,
        "4. ACTIONABLE IMPROVEMENT RECOMMENDATIONS",
        "-" * 76
    ])

    for idx, rec in enumerate(analysis.get("recommendations", []), 1):
        report_lines.append(f"[{idx}] {rec['title']} ({rec['priority']} Priority - {rec['category']})")
        report_lines.append(f"    {rec['description']}")
        report_lines.append("")

    report_lines.extend([
        "-" * 76,
        "5. METHODOLOGY & EDUCATIONAL DISCLAIMER",
        "-" * 76,
        "Model: Scikit-learn TF-IDF N-Gram Vectorizer + Rule-Based Skill Extraction + Cosine Similarity.",
        "DISCLAIMER: REXUMA AI is an educational analysis platform designed by NEXORYTH.",
        "The compatibility score is an algorithmic approximation of resume-job alignment",
        "and does not represent an official ATS score, guarantee interview invitations, or",
        "endorse misleading resume statements. Always represent your genuine experience.",
        "=" * 76,
        "                   REXUMA AI - End of Analysis Report",
        "=" * 76
    ])

    return "\n".join(report_lines)


def generate_pdf_report(analysis: Dict[str, Any], filename: str = "Resume.pdf") -> bytes:
    """
    Generates a PDF report using ReportLab.
    Returns bytes of the compiled PDF.
    """
    if not REPORTLAB_AVAILABLE:
        # Fallback to plain text bytes
        return generate_txt_report(analysis, filename).encode("utf-8")

    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    # Custom styles
    brand_title_style = ParagraphStyle(
        'BrandTitle',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=colors.HexColor('#0F172A')
    )
    subtitle_style = ParagraphStyle(
        'SubTitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=10,
        leading=13,
        textColor=colors.HexColor('#64748B')
    )
    section_heading = ParagraphStyle(
        'SectionHead',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#1E293B'),
        spaceBefore=12,
        spaceAfter=6
    )
    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#334155')
    )
    bold_label = ParagraphStyle(
        'BoldLabel',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=13,
        textColor=colors.HexColor('#0F172A')
    )
    score_big = ParagraphStyle(
        'ScoreBig',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=28,
        leading=32,
        textColor=colors.HexColor('#2563EB'),
        alignment=1
    )
    disclaimer_style = ParagraphStyle(
        'Disclaimer',
        parent=styles['Normal'],
        fontName='Helvetica-Oblique',
        fontSize=7.5,
        leading=10,
        textColor=colors.HexColor('#64748B')
    )

    elements = []
    profile = analysis["candidate_profile"]
    date_str = datetime.now().strftime("%B %d, %Y - %H:%M")

    # Header
    elements.append(Paragraph("REXUMA AI", brand_title_style))
    elements.append(Paragraph("Intelligent Resume Analysis & Job Matching Platform | Team NEXORYTH", subtitle_style))
    elements.append(Paragraph(f"Analysis Date: {date_str} | Source: {filename}", subtitle_style))
    elements.append(Spacer(1, 10))
    elements.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor('#2563EB'), spaceAfter=15))

    # Candidate Meta Table
    meta_data = [
        [
            Paragraph("<b>Candidate Name:</b>", bold_label),
            Paragraph(profile.get('candidate_name', 'Not Detected'), body_style),
            Paragraph("<b>Email:</b>", bold_label),
            Paragraph(profile.get('email', 'Not Detected'), body_style)
        ],
        [
            Paragraph("<b>Phone:</b>", bold_label),
            Paragraph(profile.get('phone', 'Not Detected'), body_style),
            Paragraph("<b>Target File:</b>", bold_label),
            Paragraph(filename, body_style)
        ]
    ]
    t_meta = Table(meta_data, colWidths=[1.3*inch, 2.2*inch, 1.0*inch, 2.5*inch])
    t_meta.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#F8FAFC')),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_meta)
    elements.append(Spacer(1, 14))

    # Scores Section
    elements.append(Paragraph("Compatibility Summary", section_heading))
    coverage_val = (
        f"{analysis['skill_coverage_score']:.1f}%"
        if analysis['skill_coverage_score'] is not None
        else "N/A"
    )
    score_data = [
        [
            Paragraph(f"{analysis['overall_match_score']:.1f}%", score_big),
            Paragraph(f"<b>Skill Coverage:</b> {coverage_val}<br/>"
                      f"<b>Text Cosine Similarity:</b> {analysis['text_similarity_score']:.1f}%<br/>"
                      f"<b>Scoring Formula:</b> (70% Skill Coverage) + (30% Text Similarity)", body_style)
        ]
    ]
    t_score = Table(score_data, colWidths=[2.2*inch, 4.8*inch])
    t_score.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#EFF6FF')),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor('#BFDBFE')),
        ('PADDING', (0, 0), (-1, -1), 8),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    elements.append(t_score)
    elements.append(Spacer(1, 12))

    # Skill Breakdown
    elements.append(Paragraph("Skill Alignment Breakdown", section_heading))
    matched_text = ", ".join(analysis["matched_skills"]) if analysis["matched_skills"] else "No direct matches identified"
    missing_text = ", ".join(analysis["missing_skills"]) if analysis["missing_skills"] else "None (100% skill coverage)"
    extra_text = ", ".join(analysis["additional_skills"][:15]) if analysis["additional_skills"] else "None"

    skills_table_data = [
        [Paragraph("<b>Matched Skills</b>", bold_label), Paragraph(matched_text, body_style)],
        [Paragraph("<b>Missing Skills (Gaps)</b>", bold_label), Paragraph(missing_text, body_style)],
        [Paragraph("<b>Additional Profile Skills</b>", bold_label), Paragraph(extra_text, body_style)]
    ]
    t_skills = Table(skills_table_data, colWidths=[1.8*inch, 5.2*inch])
    t_skills.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (0, -1), colors.HexColor('#F1F5F9')),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('PADDING', (0, 0), (-1, -1), 6),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
    ]))
    elements.append(t_skills)
    elements.append(Spacer(1, 12))

    # Recommendations
    elements.append(Paragraph("Actionable Recommendations", section_heading))
    recs = analysis.get("recommendations", [])
    rec_table_data = []
    for r in recs:
        p_text = f"<b>[{r['priority']} Priority - {r['category']}] {r['title']}</b><br/>{r['description']}"
        rec_table_data.append([Paragraph(p_text, body_style)])

    if rec_table_data:
        t_recs = Table(rec_table_data, colWidths=[7.0*inch])
        t_recs.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#FAFAFA')),
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#E2E8F0')),
            ('PADDING', (0, 0), (-1, -1), 6),
        ]))
        elements.append(t_recs)

    elements.append(Spacer(1, 14))
    elements.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor('#94A3B8'), spaceAfter=8))
    elements.append(Paragraph(
        "<b>Educational Disclaimer:</b> REXUMA AI is developed by NEXORYTH for career readiness analysis. "
        "The compatibility score uses TF-IDF cosine text similarity and weighted keyword coverage. "
        "It does not guarantee employment or predict third-party ATS outcomes. Candidates should always present accurate qualifications.",
        disclaimer_style
    ))

    doc.build(elements)
    buffer.seek(0)
    return buffer.getvalue()
