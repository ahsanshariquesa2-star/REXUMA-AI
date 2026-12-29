"""
REXUMA AI - Main Streamlit Application (UI/UX 3.0)
Development Team: NEXORYTH
Product: REXUMA AI
Category: AI Resume Intelligence & Job Matching Platform
Tagline: From Resume to Opportunity.
"""

import html
import io
from datetime import datetime
from pathlib import Path
import streamlit as st
import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Spacer

# Core logic imports (backend modules untouched)
from pdf_extractor import extract_text_from_pdf
from skill_extractor import analyze_resume_profile
from analyzer import match_resume_to_job, analyze_job_description
from report_generator import generate_txt_report, generate_pdf_report
from ui_components import (
    SIDEBAR_ROCKET_SVG,
    HERO_ILLUSTRATION_SVG,
    PROMO_TARGET_SVG,
    build_sidebar_brand_html,
    compute_dashboard_metrics,
    render_html,
    render_page_header_html,
    render_score_donut_html,
    render_skill_bars_html,
    render_insights_html,
    render_activity_html,
    render_actions_html,
    render_quick_workflow_html,
    render_test_results_table_html,
    render_founder_profile_html,
)

# Setup paths
BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
STYLE_PATH = ASSETS_DIR / "style.css"
ICON_PATH = ASSETS_DIR / "rexuma_icon.png"

# Streamlit Page Config
st.set_page_config(
    page_title="REXUMA AI – AI Resume Analyzer & Job Matching",
    page_icon=str(ICON_PATH) if ICON_PATH.exists() else "⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_css() -> None:
    """Loads CSS without blank lines so CommonMark never splits the <style> block."""
    if STYLE_PATH.exists():
        raw_css = STYLE_PATH.read_text(encoding="utf-8")
        compact_css = "\n".join(line for line in raw_css.splitlines() if line.strip())
        st.markdown(f"<style>\n{compact_css}\n</style>", unsafe_allow_html=True)


load_css()


# Sample Data for Demonstrations and Quick Testing
SAMPLE_RESUMES = {
    "Senior Full-Stack Developer": """
Alex Morgan
alex.morgan.tech@example.com | +1 (555) 234-5678 | San Francisco, CA
GitHub: github.com/alexmorgan | LinkedIn: linkedin.com/in/alexmorgan

SUMMARY
Innovative Full Stack Software Engineer with 6+ years of experience designing, architecting,
and deploying distributed cloud applications. Proven track record optimizing microservices,
scaling RESTful APIs, collaborating with cross-functional teams to build reliable, high-performance web applications, and implementing robust CI/CD pipelines.

EDUCATION
Bachelor of Technology in Computer Science and Engineering | 2018
University of Technology

CERTIFICATIONS
- AWS Certified Solutions Architect - Associate
- Certified Kubernetes Administrator (CKA)

TECHNICAL SKILLS
- Programming Languages: Python, JavaScript, TypeScript, Java, SQL, Bash
- Web & Backend: React, Next.js, Node.js, Express, Django, FastAPI, REST API, GraphQL, Tailwind CSS
- Cloud & DevOps: AWS, Docker, Kubernetes, CI/CD, Git, GitHub Actions, Linux, Terraform, Nginx
- Databases: PostgreSQL, MySQL, MongoDB, Redis
- Core Practices: Microservices, System Design, Data Structures, Algorithms, Unit Testing, Agile, Scrum, Communication, Problem Solving

PROFESSIONAL EXPERIENCE
Senior Software Engineer | CloudScale Systems (2021 - Present)
- Architected high-throughput microservices using Python FastAPI, PostgreSQL, and Redis caching.
- Spearheaded container migration using Docker and Kubernetes, reducing deployment time by 45%.
- Implemented automated CI/CD workflows using GitHub Actions and Terraform for AWS infrastructure.
- Mentored junior engineers and led Agile sprint planning sessions.

Full Stack Developer | NexaSoft Innovations (2018 - 2021)
- Developed responsive web interfaces in React and TypeScript with Tailwind CSS.
- Built backend APIs with Node.js and Express; managed PostgreSQL databases.
- Integrated third-party payment gateways and WebSocket real-time notification feeds.
""",
    "AI & Data Science Specialist": """
Dr. Sophia Chen
sophia.chen.ai@example.com | +1 (555) 987-6543 | Boston, MA

SUMMARY
Lead Data Scientist and Machine Learning Engineer with strong background in Artificial Intelligence,
Deep Learning, Natural Language Processing, and Computer Vision. Experienced in building LLM applications
and predictive models.

EDUCATION
Doctor of Philosophy in Computer Science | 2020
Master of Science in Data Science | 2016

CERTIFICATIONS
- TensorFlow Developer Certificate
- DeepLearning.AI Specialization

TECHNICAL SKILLS
- Languages: Python, R, SQL, C++
- AI / ML / NLP: Machine Learning, Deep Learning, NLP, Computer Vision, Transformers, LLMs, Scikit-learn, TensorFlow, PyTorch, Hugging Face, NLTK, OpenCV
- Data Processing: Pandas, NumPy, Data Analysis, Data Visualization, Matplotlib, Seaborn, Tableau, Apache Spark
- Cloud & MLOps: AWS, Docker, Git, Linux, BigQuery
- Soft Skills: Leadership, Problem Solving, Analytical Thinking, Research, Written Communication

EXPERIENCE
Lead ML Scientist | DeepInsight Labs (2020 - Present)
- Designed domain-adapted transformer models for clinical NLP extraction with 92% F1 score.
- Built scalable training pipelines using PyTorch, Hugging Face, and Docker on AWS GPU clusters.
- Published 4 peer-reviewed conference papers on generative model distillation.
""",
    "Junior Web Developer": """
Jordan Rivera
jordan.rivera.dev@example.com | +1 (555) 345-6789 | Austin, TX

SUMMARY
Enthusiastic Junior Developer with a passion for modern front-end web development and UI design.
Looking to contribute front-end skills to high-growth development teams.

EDUCATION
Bachelor of Science in Information Technology | 2023

TECHNICAL SKILLS
- Languages: HTML, CSS, JavaScript
- Frameworks: React, Bootstrap
- Tools: Git, GitHub, VS Code
- Soft Skills: Teamwork, Communication, Time Management, Adaptability

PROJECTS
- Personal Portfolio Website: Responsive portfolio built with React and CSS3.
- Task Tracker App: Single-page application using JavaScript, HTML5, and LocalStorage.
""",
}

SAMPLE_JOB_DESCRIPTIONS = {
    "Senior Full-Stack Engineer": """
Role: Senior Full Stack Engineer
Location: Remote / Hybrid

About The Role:
We are seeking an experienced Senior Full-Stack Engineer to build reliable, high-performance web applications.
You will collaborate with cross-functional teams to design modern microservices and craft responsive front-end user interfaces.

Required Technical Skills:
- Proficiency in Python, JavaScript, or TypeScript.
- Strong hands-on experience with modern front-end frameworks (React or Next.js).
- Extensive backend development experience with FastAPI, Django, or Node.js.
- Solid experience with relational databases (PostgreSQL, MySQL) and caching with Redis.
- Hands-on experience with Docker, Kubernetes, and AWS cloud services.
- Proficiency in CI/CD pipeline automation and Git version control.

Preferred Qualifications:
- Experience with GraphQL, Microservices architecture, and Terraform.
- Familiarity with Agile / Scrum methodologies.
- Excellent communication and problem-solving skills.
- Bachelor's degree in Computer Science, Software Engineering, or equivalent experience.
""",
    "Machine Learning & AI Engineer": """
Role: Machine Learning Engineer (AI & NLP)
Department: Core AI Team

Job Overview:
Join our AI Research and Engineering team to develop next-generation natural language and predictive systems.

Required Qualifications & Skills:
- Advanced proficiency in Python and SQL.
- Deep expertise in Machine Learning, Deep Learning, and NLP (Natural Language Processing).
- Practical experience with PyTorch, TensorFlow, Scikit-learn, and Hugging Face Transformers.
- Strong knowledge of Data Analysis, Pandas, NumPy, and Data Visualization.
- Experience deploying machine learning models using Docker on AWS or GCP.
- Strong foundation in Data Structures, Algorithms, and System Design.

Education & Experience:
- Master's or Ph.D. in Computer Science, Data Science, Artificial Intelligence, or related technical field.
- 3+ years of hands-on industry experience building and deploying ML models.
""",
    "Cloud & DevOps Engineer": """
Role: Senior Cloud Infrastructure & DevOps Engineer

Responsibilities:
- Build and maintain scalable multi-region cloud infrastructure on AWS.
- Implement automated CI/CD pipelines using GitHub Actions and Jenkins.
- Manage Kubernetes clusters, Helm charts, and containerized deployments with Docker.
- Write infrastructure-as-code using Terraform and Ansible.
- Configure monitoring and observability with Prometheus, Grafana, and Linux system tools.

Requirements:
- 4+ years of DevOps or Cloud Engineering experience.
- Deep expertise in AWS, Linux, Docker, Kubernetes, and CI/CD.
- Experience with Python or Bash scripting.
- Certifications such as AWS Certified Solutions Architect or CKA are a huge plus.
""",
}

NAV_ITEMS = [
    ("Dashboard", ":material/home:"),
    ("Resume Analyzer", ":material/description:"),
    ("Job Matching", ":material/work:"),
    ("Reports", ":material/bar_chart:"),
    ("Insights", ":material/lightbulb:"),
    ("Settings", ":material/settings:"),
    ("About", ":material/info:"),
    ("Help & Support", ":material/headset_mic:"),
]


# --------------------------------------------------------------------------
# SESSION STATE & HELPERS
# --------------------------------------------------------------------------

def init_session_state() -> None:
    defaults = {
        "nav_page": "Dashboard",
        "analysis_results": None,
        "resume_text_cache": "",
        "resume_filename": "Resume.pdf",
        "resume_file_meta": None,
        "jd_input_text": "",
        "last_uploaded_sig": None,
        "activity_log": [],
        "analysis_history": [],
        "user_name": "Candidate",
        "show_raw_text_default": False,
        "global_search": "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


init_session_state()


def log_activity(title: str, badge: str = "badge-blue", icon: str = "•") -> None:
    """Prepends a real timestamped event to the session activity log."""
    now = datetime.now()
    log = st.session_state.activity_log
    if log and log[0]["title"] == title and (now - log[0]["timestamp"]).total_seconds() < 3:
        return
    log.insert(0, {"title": title, "badge": badge, "icon": icon, "timestamp": now})
    st.session_state.activity_log = log[:20]


def navigate_to(page_name: str) -> None:
    st.session_state.nav_page = page_name
    st.rerun()


def execute_matching(resume_text: str, jd_text: str) -> bool:
    """Validates inputs and runs match_resume_to_job() with structured status feedback."""
    if not resume_text or len(resume_text.strip()) < 30:
        st.error("Please provide a valid resume (upload a PDF or select a sample) before analyzing.")
        return False
    if not jd_text or len(jd_text.strip()) < 30:
        st.error("Please enter a job description with sufficient text (at least 30 characters).")
        return False

    with st.status("Running REXUMA AI Intelligence Engine...", expanded=True) as status:
        st.write("Extracting candidate skills, education, and experience profile...")
        st.write("Vectorizing resume and job description with TF-IDF n-grams...")
        analysis = match_resume_to_job(resume_text, jd_text)
        st.write("Computing skill coverage, cosine similarity, and recommendations...")

        st.session_state.analysis_results = analysis
        st.session_state.analysis_history.insert(0, {
            "timestamp": datetime.now(),
            "resume_filename": st.session_state.resume_filename,
            "overall_score": analysis["overall_match_score"],
            "skill_coverage": analysis["skill_coverage_score"],
            "text_similarity": analysis["text_similarity_score"],
            "matched_count": analysis["matched_skills_count"],
            "missing_count": analysis["missing_skills_count"],
            "analysis": analysis,
        })
        st.session_state.analysis_history = st.session_state.analysis_history[:10]
        log_activity(
            f"Analysis completed – {analysis['overall_match_score']:.0f}% match",
            badge="badge-green",
            icon="✓",
        )
        status.update(label="Analysis completed successfully!", state="complete", expanded=False)

    st.success("Analysis completed successfully!")
    return True


def render_charts_pair(analysis: dict) -> None:
    """Renders responsive light-themed Matplotlib Donut and Bar charts side by side."""
    overall_score = analysis["overall_match_score"]
    coverage_score = analysis["skill_coverage_score"]
    text_similarity = analysis["text_similarity_score"]

    v_col1, v_col2 = st.columns(2, gap="medium")

    with v_col1:
        with st.container(border=True):
            st.markdown("#### 🎯 Skill Alignment Breakdown")
            fig_donut, ax_donut = plt.subplots(figsize=(5, 3.1), dpi=150)
            fig_donut.patch.set_facecolor("#FFFFFF")
            ax_donut.set_facecolor("#FFFFFF")

            matched_c = len(analysis["matched_skills"])
            missing_c = len(analysis["missing_skills"])
            extra_c = len(analysis["additional_skills"])

            pie_slices = []
            if matched_c > 0:
                pie_slices.append(("Matched Skills", matched_c, "#10B981"))
            if missing_c > 0:
                pie_slices.append(("Missing Skills", missing_c, "#F43F5E"))
            if extra_c > 0:
                pie_slices.append(("Additional Skills", extra_c, "#2563EB"))

            if not pie_slices:
                labels, sizes, colors_list, autopct_fmt = ["No JD Skills"], [1], ["#94A3B8"], None
            else:
                labels = [s[0] for s in pie_slices]
                sizes = [s[1] for s in pie_slices]
                colors_list = [s[2] for s in pie_slices]
                autopct_fmt = "%1.1f%%"

            wedges, texts, autotexts = ax_donut.pie(
                sizes,
                labels=labels,
                autopct=autopct_fmt,
                startangle=140,
                colors=colors_list,
                wedgeprops=dict(width=0.42, edgecolor="#FFFFFF", linewidth=2),
                textprops=dict(color="#1E293B", fontsize=8, fontweight="600"),
            )
            for autotext in autotexts:
                autotext.set_color("#FFFFFF")
                autotext.set_fontweight("bold")
                autotext.set_fontsize(8)

            ax_donut.set_title("Distribution of Extracted Skills", color="#0F172A", fontsize=10, fontweight="bold", pad=10)
            plt.tight_layout()
            st.pyplot(fig_donut, width="stretch")
            plt.close(fig_donut)

    with v_col2:
        with st.container(border=True):
            st.markdown("#### 📈 Compatibility Metrics Comparison")
            fig_bar, ax_bar = plt.subplots(figsize=(5, 3.1), dpi=150)
            fig_bar.patch.set_facecolor("#FFFFFF")
            ax_bar.set_facecolor("#FFFFFF")

            metrics_names = ["Skill Coverage", "Text Similarity", "Overall Match"]
            metrics_vals = [
                coverage_score if coverage_score is not None else 0.0,
                text_similarity,
                overall_score,
            ]
            bar_colors = ["#2563EB", "#7C3AED", "#10B981"]

            bars = ax_bar.barh(metrics_names, metrics_vals, color=bar_colors, height=0.5, edgecolor="none")
            ax_bar.set_xlim(0, 118)
            ax_bar.tick_params(colors="#475569", labelsize=8)
            ax_bar.spines["top"].set_visible(False)
            ax_bar.spines["right"].set_visible(False)
            ax_bar.spines["left"].set_color((0.06, 0.09, 0.16, 0.15))
            ax_bar.spines["bottom"].set_color((0.06, 0.09, 0.16, 0.15))
            ax_bar.grid(axis="x", color=(0.06, 0.09, 0.16, 0.08), linestyle="--")

            for bar in bars:
                w = bar.get_width()
                ax_bar.text(
                    w + 2,
                    bar.get_y() + bar.get_height() / 2,
                    f"{w:.1f}%",
                    va="center",
                    color="#0F172A",
                    fontsize=8,
                    fontweight="bold",
                )

            ax_bar.set_title("Algorithmic Score Breakdown", color="#0F172A", fontsize=10, fontweight="bold", pad=10)
            plt.tight_layout()
            st.pyplot(fig_bar, width="stretch")
            plt.close(fig_bar)


def render_skill_comparison_cards(analysis: dict) -> None:
    """Renders 3-column Matched, Missing, and Additional candidate skill cards."""
    col_s1, col_s2, col_s3 = st.columns(3, gap="medium")

    with col_s1:
        pills = (
            "".join(f"<span class='skill-pill skill-pill-matched'>{html.escape(s)}</span>" for s in analysis["matched_skills"])
            if analysis["matched_skills"]
            else "<p style='color:#64748B; font-size:0.85rem;'>No common skills detected between the resume and job requirements.</p>"
        )
        render_html(
            f"""
            <div class="saas-card" style="min-height:195px;">
                <div style="font-weight:700; color:#047857; margin-bottom:0.75rem; display:flex; justify-content:space-between;">
                    <span>✓ Matched Skills</span><span>{len(analysis['matched_skills'])}</span>
                </div>
                <div>{pills}</div>
            </div>
            """
        )

    with col_s2:
        pills = (
            "".join(f"<span class='skill-pill skill-pill-missing'>{html.escape(s)}</span>" for s in analysis["missing_skills"])
            if analysis["missing_skills"]
            else "<p style='color:#047857; font-size:0.85rem;'>None! The candidate matches 100% of the recognized job skills.</p>"
        )
        render_html(
            f"""
            <div class="saas-card" style="min-height:195px;">
                <div style="font-weight:700; color:#BE123C; margin-bottom:0.75rem; display:flex; justify-content:space-between;">
                    <span>⚠️ Missing Skills (Gaps)</span><span>{len(analysis['missing_skills'])}</span>
                </div>
                <div>{pills}</div>
            </div>
            """
        )

    with col_s3:
        if analysis["additional_skills"]:
            pills_html = "".join(
                f"<span class='skill-pill skill-pill-extra'>{html.escape(s)}</span>"
                for s in analysis["additional_skills"][:20]
            )
            extra_notice = (
                f"<br><span style='font-size:0.74rem; color:#64748B;'>+ {len(analysis['additional_skills']) - 20} more</span>"
                if len(analysis["additional_skills"]) > 20
                else ""
            )
            body_html = f"<div>{pills_html}{extra_notice}</div>"
        else:
            body_html = "<p style='color:#64748B; font-size:0.85rem;'>No additional skills identified.</p>"
        render_html(
            f"""
            <div class="saas-card" style="min-height:195px;">
                <div style="font-weight:700; color:#1D4ED8; margin-bottom:0.75rem; display:flex; justify-content:space-between;">
                    <span>⚡ Additional Candidate Skills</span><span>{len(analysis['additional_skills'])}</span>
                </div>
                {body_html}
            </div>
            """
        )


def render_full_analysis_dashboard(analysis: dict, show_nav_shortcuts: bool = True) -> None:
    """Renders the complete analysis results dashboard, charts, breakdowns, and downloads."""
    profile = analysis["candidate_profile"]
    overall_score = analysis["overall_match_score"]
    coverage_score = analysis["skill_coverage_score"]
    text_similarity = analysis["text_similarity_score"]

    st.markdown("---")
    st.markdown("### 📊 Analysis Results & Intelligence Breakdown")

    if overall_score >= 70:
        pill_cls, status_label = "pill-success", "Strong Fit"
    elif overall_score >= 45:
        pill_cls, status_label = "pill-warning", "Moderate Fit"
    else:
        pill_cls, status_label = "pill-danger", "Low Alignment"

    render_html(
        f"""
        <div class="score-hero-card">
            <div style="font-size:0.84rem; font-weight:700; color:#475569; text-transform:uppercase; letter-spacing:0.06em;">
                Overall Compatibility Score
            </div>
            <div class="score-display-number">{overall_score:.1f}%</div>
            <div class="score-status-pill {pill_cls}" style="margin-bottom:0.65rem;">
                Status: {status_label}
            </div>
            <div style="color:#334155; font-size:0.9rem; max-width:640px; margin:0 auto;">
                {html.escape(analysis['score_explanation'])}
            </div>
        </div>
        """
    )

    if show_nav_shortcuts:
        n1, n2, n3 = st.columns(3, gap="medium")
        with n1:
            if st.button("📑 Open Report & Export PDF", key=f"goto_rep_{st.session_state.nav_page}", type="primary", width="stretch"):
                navigate_to("Reports")
        with n2:
            if st.button("💡 View Career Insights", key=f"goto_ins_{st.session_state.nav_page}", type="secondary", width="stretch"):
                navigate_to("Insights")
        with n3:
            if st.button("🏠 Back to Dashboard", key=f"goto_dash_{st.session_state.nav_page}", type="secondary", width="stretch"):
                navigate_to("Dashboard")
        render_html("<div style='height:0.5rem;'></div>")

    # 5 Key Metrics Cards
    m1, m2, m3, m4, m5 = st.columns(5)
    cov_display = f"{coverage_score:.1f}%" if coverage_score is not None else "N/A"
    metrics = [
        (m1, "Overall Match", f"{overall_score:.1f}%", "#2563EB"),
        (m2, "Skill Coverage", cov_display, "#0F172A"),
        (m3, "Text Similarity", f"{text_similarity:.1f}%", "#7C3AED"),
        (m4, "Matched Skills", str(analysis["matched_skills_count"]), "#10B981"),
        (m5, "Missing Skills", str(analysis["missing_skills_count"]), "#F43F5E"),
    ]
    for col, lbl, val, clr in metrics:
        with col:
            render_html(
                f"""
                <div class="metric-card">
                    <div class="metric-label">{lbl}</div>
                    <div class="metric-value" style="color:{clr};">{val}</div>
                </div>
                """
            )

    render_html("<div style='height:0.75rem;'></div>")
    render_charts_pair(analysis)

    st.markdown("### 🔍 Skill Comparison Analysis")
    render_skill_comparison_cards(analysis)

    # Extracted Qualifications & Profile Details
    st.markdown("### 🎓 Extracted Qualifications & Profile")
    q_col1, q_col2 = st.columns(2, gap="medium")

    with q_col1:
        exp_years = profile["experience"].get("estimated_years")
        exp_str = f"{exp_years} years indicated" if exp_years is not None else "Not explicitly stated"
        render_html(
            f"""
            <div class="saas-card">
                <h4 style="margin-bottom:0.5rem;">Candidate Identity</h4>
                <p style="color:#334155; font-size:0.88rem; line-height:1.65; margin-bottom:0;">
                    <b>Name:</b> {html.escape(str(profile.get('candidate_name', 'Not reliably identified')))}<br/>
                    <b>Email:</b> {html.escape(str(profile.get('email', 'Not detected')))}<br/>
                    <b>Phone:</b> {html.escape(str(profile.get('phone', 'Not detected')))}<br/>
                    <b>Identified Experience:</b> {html.escape(exp_str)}
                </p>
            </div>
            """
        )

    with q_col2:
        edu_list = profile.get("education", [])
        certs_list = profile.get("certifications", [])
        edu_str = (
            "<br/>".join(
                f"• <b>{html.escape(e['degree'])}</b> in {html.escape(e['field'])} ({html.escape(str(e['year']))})"
                for e in edu_list
            )
            if edu_list
            else "None explicitly detected"
        )
        cert_str = (
            "<br/>".join(f"• {html.escape(c)}" for c in certs_list)
            if certs_list
            else "None explicitly detected"
        )
        render_html(
            f"""
            <div class="saas-card">
                <h4 style="margin-bottom:0.5rem;">Academic & Certifications</h4>
                <div style="color:#334155; font-size:0.88rem; line-height:1.55;">
                    <b>Education:</b><br/>{edu_str}<br/><br/>
                    <b>Certifications:</b><br/>{cert_str}
                </div>
            </div>
            """
        )

    # Recommendations
    st.markdown("### 💡 Actionable Improvement Recommendations")
    for r in analysis.get("recommendations", []):
        p_class = "rec-card-high" if r["priority"] == "High" else ("rec-card-medium" if r["priority"] == "Medium" else "rec-card-essential")
        b_class = "rec-badge-high" if r["priority"] == "High" else ("rec-badge-medium" if r["priority"] == "Medium" else "rec-badge-essential")
        render_html(
            f"""
            <div class="rec-card {p_class}">
                <span class="rec-badge {b_class}">{html.escape(r['priority'])} Priority • {html.escape(r['category'])}</span>
                <h4 style="margin:0.2rem 0 0.35rem 0; font-size:1.02rem;">{html.escape(r['title'])}</h4>
                <p style="color:#334155; font-size:0.88rem; line-height:1.5; margin:0;">
                    {html.escape(r['description'])}
                </p>
            </div>
            """
        )

    # Download Report Section
    st.markdown("### 📥 Download Analysis Report")
    dl_col1, dl_col2 = st.columns(2, gap="medium")
    base_stem = st.session_state.resume_filename.replace(".pdf", "")

    txt_content = generate_txt_report(analysis, filename=st.session_state.resume_filename)
    with dl_col1:
        if st.download_button(
            label="📄 Download Plain-Text Report (.txt)",
            data=txt_content,
            file_name=f"REXUMA_AI_Report_{base_stem}.txt",
            mime="text/plain",
            width="stretch",
            key=f"dl_txt_{st.session_state.nav_page}",
        ):
            log_activity(f"Downloaded TXT report ({base_stem}.txt)", badge="badge-blue", icon="📄")

    try:
        pdf_bytes = generate_pdf_report(analysis, filename=st.session_state.resume_filename)
        with dl_col2:
            if st.download_button(
                label="📑 Download Formatted PDF Report (.pdf)",
                data=pdf_bytes,
                file_name=f"REXUMA_AI_Report_{base_stem}.pdf",
                mime="application/pdf",
                width="stretch",
                key=f"dl_pdf_{st.session_state.nav_page}",
            ):
                log_activity(f"Downloaded PDF report ({base_stem}.pdf)", badge="badge-purple", icon="📑")
    except Exception as e:
        st.warning(f"PDF generation encountered an error: {e}. Plain text report remains available.")

    # Methodology & Educational Disclaimer
    render_html(
        """
        <div class="saas-card" style="background:#F8FAFC; margin-top:1rem;">
            <h5 style="margin-bottom:0.35rem;">Scoring Methodology & Educational Transparency</h5>
            <p style="color:#475569; font-size:0.83rem; line-height:1.55; margin-bottom:0;">
                <b>Algorithm:</b> Scikit-Learn TF-IDF N-Gram Vectorizer with Cosine Text Similarity + Rule-Based Skill Coverage.<br/>
                <b>Formula:</b> <code>Overall Score = (0.70 × Skill Coverage Score) + (0.30 × Text Similarity Score)</code><br/>
                <b>Important Notice:</b> REXUMA AI provides an educational compatibility assessment developed by NEXORYTH.
                It does not claim to be an official corporate ATS score, guarantee interview selection, or validate false claims.
            </p>
        </div>
        """
    )


# --------------------------------------------------------------------------
# PREMIUM DARK NAVY LEFT SIDEBAR
# --------------------------------------------------------------------------
with st.sidebar:
    render_html(build_sidebar_brand_html(ICON_PATH))

    for label, icon_name in NAV_ITEMS:
        is_active = st.session_state.nav_page == label
        if st.button(
            label,
            key=f"nav_{label}",
            icon=icon_name,
            type="primary" if is_active else "secondary",
            width="stretch",
        ):
            st.session_state.nav_page = label
            st.rerun()

    with st.container(key="sidebar_promo"):
        render_html(
            f"""
            <div>{SIDEBAR_ROCKET_SVG}</div>
            <div class="sidebar-promo-title">Build a Better<br/>Career with<br/>REXUMA AI</div>
            """
        )
        if st.button("Get Started →", key="sidebar_get_started", type="primary", width="stretch"):
            navigate_to("Resume Analyzer")

    render_html(
        """
        <div class="sidebar-footer">
            © 2026 REXUMA AI • v3.0<br/>
            Engineered by <b style="color:#93C5FD;">NEXORYTH</b>
        </div>
        """
    )


# --------------------------------------------------------------------------
# TOP NAVIGATION BAR
# --------------------------------------------------------------------------
with st.container(key="top_navbar"):
    top_left, top_right = st.columns([2.2, 1.3], vertical_alignment="center")
    with top_left:
        search_query = st.text_input(
            "Search",
            placeholder="🔍  Search anything... (pages, skills, insights)",
            label_visibility="collapsed",
            key="global_search",
        )
    with top_right:
        safe_user = html.escape(st.session_state.user_name.strip() or "Candidate")
        initial = safe_user[0].upper() if safe_user else "C"
        render_html(
            f"""
            <div class="topbar-user-wrap">
                <div class="topbar-status"><span class="status-dot"></span> Online</div>
                <div class="topbar-profile">
                    <div class="topbar-avatar">{initial}</div>
                    <div class="topbar-welcome">Welcome,<b>{safe_user}</b></div>
                </div>
            </div>
            """
        )

if search_query and search_query.strip():
    q = search_query.strip().lower()
    matched_pages = [name for name, _ in NAV_ITEMS if q in name.lower()]
    matched_skills = []
    if st.session_state.analysis_results:
        all_sk = st.session_state.analysis_results["candidate_profile"]["skills"]["all_skills"]
        matched_skills = [s for s in all_sk if q in s.lower()][:8]

    with st.container(border=True):
        st.caption(f"Search results for **{search_query.strip()}**")
        if matched_pages:
            p_cols = st.columns(min(len(matched_pages), 4))
            for idx, pg in enumerate(matched_pages[:4]):
                with p_cols[idx]:
                    if st.button(f"Open {pg} →", key=f"search_jump_{pg}", width="stretch"):
                        navigate_to(pg)
        if matched_skills:
            st.markdown("Matching resume skills: " + ", ".join(f"`{s}`" for s in matched_skills))
        if not matched_pages and not matched_skills:
            st.info("No matching page or extracted skill found for your query.")


# --------------------------------------------------------------------------
# PAGE 1: DASHBOARD
# --------------------------------------------------------------------------
if st.session_state.nav_page == "Dashboard":
    analysis = st.session_state.analysis_results
    dash_data = compute_dashboard_metrics(analysis)
    has_resume = bool(st.session_state.resume_text_cache and len(st.session_state.resume_text_cache.strip()) >= 30)
    has_jd = bool(st.session_state.jd_input_text and len(st.session_state.jd_input_text.strip()) >= 30)

    # 1. Hero Banner
    with st.container(key="hero_banner"):
        h_left, h_right = st.columns([1.18, 1.0], vertical_alignment="center")
        with h_left:
            if dash_data["has_analysis"]:
                chip_txt = f"Active Analysis: {html.escape(st.session_state.resume_filename)} • {dash_data['overall_score']:.0f}% Match"
            elif has_resume:
                chip_txt = f"Resume Ready: {html.escape(st.session_state.resume_filename)}"
            else:
                chip_txt = "No Resume Uploaded Yet • Ready to Start"

            render_html(
                f"""
                <div class="hero-status-chip">⚡ {chip_txt}</div>
                <div class="hero-kicker">Welcome to REXUMA AI 👋</div>
                <div class="hero-heading">Smarter Analysis. Better Opportunities.</div>
                <div class="hero-desc">
                    Upload your resume and job description to get AI-powered matching,
                    insights and recommendations.
                </div>
                """
            )
            cta1, cta2 = st.columns([1, 1.1])
            with cta1:
                if st.button("Start Analysis →", key="hero_start_btn", type="primary", width="stretch"):
                    navigate_to("Resume Analyzer")
            with cta2:
                if not dash_data["has_analysis"]:
                    if st.button("Run Sample Demo", key="hero_demo_btn", type="secondary", width="stretch"):
                        st.session_state.resume_text_cache = SAMPLE_RESUMES["Senior Full-Stack Developer"]
                        st.session_state.resume_filename = "Sample_Senior_FullStack.txt"
                        st.session_state.resume_file_meta = None
                        st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"]
                        log_activity("Loaded sample demo profile", badge="badge-blue", icon="📄")
                        execute_matching(st.session_state.resume_text_cache, st.session_state.jd_input_text)
                        st.rerun()
                else:
                    if st.button("View Full Report", key="hero_rep_btn", type="secondary", width="stretch"):
                        navigate_to("Reports")
        with h_right:
            render_html(HERO_ILLUSTRATION_SVG)

    # 2. Quick Workflow Strip
    with st.container(key="quick_workflow"):
        render_html(
            render_quick_workflow_html(
                has_resume=has_resume,
                has_jd=has_jd,
                has_analysis=dash_data["has_analysis"],
            )
        )

    # 3. Middle Row: Analysis Score | Skill Match Overview | Key Insights
    c1, c2, c3 = st.columns([1.0, 1.25, 1.1], gap="medium")

    with c1:
        with st.container(key="score_card"):
            with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
                render_html('<div class="card-head-left">🏆 Analysis Score</div>')
                if st.button("View Details →", key="dash_view_details", type="tertiary"):
                    navigate_to("Reports" if dash_data["has_analysis"] else "Resume Analyzer")

            render_html(
                render_score_donut_html(
                    score=dash_data["overall_score"],
                    status_label=dash_data["status_label"],
                    status_class=dash_data["status_class"],
                    skill_coverage=dash_data["skill_coverage"],
                    text_similarity=dash_data["text_similarity"],
                )
            )

    with c2:
        with st.container(key="skill_card"):
            with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
                render_html('<div class="card-head-left">📊 Skill Match Overview</div>')
                if st.button("Compare →", key="dash_compare_skills", type="tertiary"):
                    navigate_to("Job Matching")

            render_html(
                render_skill_bars_html(
                    dash_data["bars"],
                    has_analysis=dash_data["has_analysis"],
                    matched_count=dash_data["matched_count"],
                    missing_count=dash_data["missing_count"],
                    extra_count=dash_data["extra_count"],
                )
            )

    with c3:
        with st.container(key="insights_card"):
            with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
                render_html('<div class="card-head-left">💡 Key Insights</div>')
                if st.button("Explore →", key="dash_explore_insights", type="tertiary"):
                    navigate_to("Insights" if dash_data["has_analysis"] else "About")

            render_html(render_insights_html(dash_data["insights"]))

    render_html("<div style='height:0.65rem;'></div>")

    # 4. Bottom Row: Recent Activity | Recommended Actions | Get Hired Faster Promo
    b1, b2, b3 = st.columns([1.1, 1.15, 1.05], gap="medium")

    with b1:
        with st.container(key="activity_card"):
            with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
                render_html('<div class="card-head-left">🕒 Recent Activity</div>')
                if st.button("View All →", key="dash_view_all", type="tertiary"):
                    navigate_to("Reports")
            render_html(render_activity_html(st.session_state.activity_log))

    with b2:
        with st.container(key="actions_card"):
            render_html('<div class="card-head"><div class="card-head-left">🚀 Recommended Actions</div></div>')
            render_html(render_actions_html(dash_data["actions"]))
            btn_label = "Improve My Resume →" if dash_data["has_analysis"] else "Start Resume Analysis →"
            if st.button(btn_label, key="dash_improve_btn", type="primary", width="stretch"):
                navigate_to("Insights" if dash_data["has_analysis"] else "Resume Analyzer")

    with b3:
        with st.container(key="promo_card"):
            p_left, p_right = st.columns([0.42, 0.58], vertical_alignment="center")
            with p_left:
                render_html(PROMO_TARGET_SVG)
            with p_right:
                render_html(
                    """
                    <div class="promo-title">Get Hired Faster!</div>
                    <div class="promo-sub">Let REXUMA AI help you stand out from the crowd.</div>
                    """
                )
                if st.button("Try Now →", key="promo_try_now", type="secondary"):
                    navigate_to("Resume Analyzer")

    # 5. Live Visual Analytics Section (shown cleanly when real analysis exists)
    if analysis is not None:
        render_html("<div style='height:0.8rem;'></div>")
        st.markdown("### 📈 Live Compatibility Visuals")
        render_charts_pair(analysis)


# --------------------------------------------------------------------------
# PAGE 2: RESUME ANALYZER WORKSPACE
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Resume Analyzer":
    render_html(
        render_page_header_html(
            "📄",
            "Resume Analyzer",
            "Upload your PDF resume, validate extracted text, and run AI-powered matching.",
            "PDFPlumber + NLP Engine",
        )
    )

    left_col, right_col = st.columns([1, 1], gap="large")
    resume_text = ""

    with left_col:
        with st.container(border=True):
            st.markdown("### 1. Upload Resume PDF")
            render_html(
                f"""
                <div class="upload-banner-box">
                    <div style="font-weight:700; color:#0F172A; font-size:0.92rem;">
                        Drag and drop your resume below or browse files
                    </div>
                    <div style="font-size:0.82rem; color:#475569; margin-top:0.2rem;">
                        Standard text-based PDFs are parsed instantly in memory without saving files to disk.
                    </div>
                    <div class="upload-spec-pills">
                        <span class="upload-spec-pill">PDF Only</span>
                        <span class="upload-spec-pill">Text-Based</span>
                        <span class="upload-spec-pill">Max 10 MB</span>
                        <span class="upload-spec-pill">Private Session</span>
                    </div>
                </div>
                """
            )

            uploaded_pdf = st.file_uploader(
                "Upload Resume (Text-based PDF, max 10MB)",
                type=["pdf"],
                help="Upload a standard text PDF resume. Scanned image-only resumes without extractable text are not supported in MVP.",
                label_visibility="collapsed",
            )

            with st.expander("✨ Or load a pre-built sample resume for instant testing", expanded=False):
                sample_choice = st.selectbox(
                    "Choose sample profile:",
                    ["(None - Use my own upload)", *list(SAMPLE_RESUMES.keys())],
                    key="sample_resume_select",
                )
                if sample_choice != "(None - Use my own upload)":
                    new_name = f"{sample_choice.replace(' ', '_')}.txt"
                    if st.session_state.resume_filename != new_name:
                        st.session_state.resume_text_cache = SAMPLE_RESUMES[sample_choice]
                        st.session_state.resume_filename = new_name
                        st.session_state.resume_file_meta = {
                            "name": new_name,
                            "size_kb": round(len(SAMPLE_RESUMES[sample_choice].encode("utf-8")) / 1024, 1),
                            "pages": 1,
                            "words": len(SAMPLE_RESUMES[sample_choice].split()),
                            "chars": len(SAMPLE_RESUMES[sample_choice]),
                        }
                        log_activity(f"Loaded sample: {sample_choice}", badge="badge-blue", icon="📄")
                    st.success(f"Loaded '{sample_choice}' sample profile!")

            if uploaded_pdf is not None:
                sig = f"{uploaded_pdf.name}:{uploaded_pdf.size}"
                st.session_state.resume_filename = uploaded_pdf.name
                with st.spinner("Extracting text and document structure from PDF..."):
                    pdf_res = extract_text_from_pdf(uploaded_pdf)

                if not pdf_res["success"]:
                    st.error(f"❌ {pdf_res['error']}")
                    if pdf_res.get("is_scanned"):
                        st.warning(
                            "⚠️ **Note:** Optical Character Recognition (OCR) is not supported in the MVP release. "
                            "Please upload a standard text-based PDF resume."
                        )
                    resume_text = ""
                else:
                    resume_text = pdf_res["text"]
                    st.session_state.resume_text_cache = resume_text
                    st.session_state.resume_file_meta = {
                        "name": uploaded_pdf.name,
                        "size_kb": round(uploaded_pdf.size / 1024, 1),
                        "pages": pdf_res["num_pages"],
                        "words": pdf_res["word_count"],
                        "chars": pdf_res["char_count"],
                    }
                    if st.session_state.last_uploaded_sig != sig:
                        st.session_state.last_uploaded_sig = sig
                        log_activity(f"Resume uploaded: {uploaded_pdf.name}", badge="badge-blue", icon="📄")
            elif st.session_state.resume_text_cache:
                resume_text = st.session_state.resume_text_cache

            if resume_text:
                meta = st.session_state.resume_file_meta or {
                    "name": st.session_state.resume_filename,
                    "size_kb": round(len(resume_text.encode("utf-8")) / 1024, 1),
                    "pages": 1,
                    "words": len(resume_text.split()),
                    "chars": len(resume_text),
                }
                render_html(
                    f"""
                    <div class="file-meta-card">
                        <div>
                            <div style="font-weight:700; color:#14532D; font-size:0.9rem;">
                                ✓ {html.escape(str(meta['name']))}
                            </div>
                            <div style="font-size:0.78rem; color:#166534;">
                                {meta['size_kb']} KB • {meta['pages']} page(s) • {meta['words']} words • {meta['chars']} chars
                            </div>
                        </div>
                        <span class="mini-pill mini-pill-green">Text Verified</span>
                    </div>
                    """
                )

                preview_profile = analyze_resume_profile(resume_text)
                tab_prof, tab_raw = st.tabs(["👤 Profile Preview", "📄 Extracted Raw Text"])
                with tab_prof:
                    p1, p2, p3 = st.columns(3)
                    p1.metric("Candidate", preview_profile.get("candidate_name", "Candidate"))
                    p2.metric("Skills Found", preview_profile["skills"]["total_skills_count"])
                    p3.metric("Degrees", len(preview_profile.get("education", [])))
                with tab_raw:
                    st.text_area(
                        "Extracted Resume Text",
                        resume_text,
                        height=200,
                        disabled=True,
                        label_visibility="collapsed",
                    )
            else:
                st.info("👆 Upload a text-based PDF resume or pick a sample resume above to continue.")

    with right_col:
        with st.container(border=True):
            st.markdown("### 2. Target Job Description")
            st.caption("Quick Fill Preset Roles:")
            b_c1, b_c2, b_c3 = st.columns(3)
            with b_c1:
                if st.button("💻 Full-Stack Dev", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"]
                    log_activity("Job description added (Full-Stack)", badge="badge-purple", icon="💼")
            with b_c2:
                if st.button("🤖 AI/ML Engineer", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Machine Learning & AI Engineer"]
                    log_activity("Job description added (AI/ML)", badge="badge-purple", icon="💼")
            with b_c3:
                if st.button("☁️ Cloud DevOps", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Cloud & DevOps Engineer"]
                    log_activity("Job description added (Cloud DevOps)", badge="badge-purple", icon="💼")

            jd_text = st.text_area(
                "Paste Target Job Description",
                value=st.session_state.jd_input_text,
                height=315,
                placeholder="Paste the complete job description here, including responsibilities and requirements...",
            )
            if jd_text != st.session_state.jd_input_text:
                st.session_state.jd_input_text = jd_text
                if len(jd_text.strip()) >= 30:
                    log_activity("Job description updated", badge="badge-purple", icon="💼")

            if jd_text and len(jd_text.strip()) > 0:
                st.caption(f"JD length: {len(jd_text.split())} words ({len(jd_text)} characters)")

    render_html("<div style='height:0.5rem;'></div>")
    c_run1, c_run2, c_run3 = st.columns([1, 1.4, 1])
    with c_run2:
        if st.button("⚡ Run Intelligent Analysis", key="run_analysis_btn", type="primary", width="stretch"):
            execute_matching(resume_text, jd_text)

    if st.session_state.analysis_results is not None:
        render_full_analysis_dashboard(st.session_state.analysis_results, show_nav_shortcuts=True)


# --------------------------------------------------------------------------
# PAGE 3: JOB MATCHING
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Job Matching":
    render_html(
        render_page_header_html(
            "💼",
            "Job Matching & Role Alignment",
            "Compare candidate qualifications against target job descriptions and visualize skill gaps.",
            "70% Skills + 30% TF-IDF",
        )
    )

    has_resume = bool(st.session_state.resume_text_cache and len(st.session_state.resume_text_cache.strip()) >= 30)
    if has_resume:
        st.success(f"Active Resume Loaded: **{st.session_state.resume_filename}**")
    else:
        st.warning("No resume is currently loaded. Upload a PDF or select a sample in **Resume Analyzer** first.")
        if st.button("Go to Resume Analyzer →", type="primary"):
            navigate_to("Resume Analyzer")

    jm_left, jm_right = st.columns([1.15, 1], gap="large")
    with jm_left:
        with st.container(border=True):
            st.markdown("### Target Job Description")
            p1, p2, p3 = st.columns(3)
            with p1:
                if st.button("💻 Full-Stack Dev", key="jm_fs", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"]
                    log_activity("Job description added (Full-Stack)", badge="badge-purple", icon="💼")
            with p2:
                if st.button("🤖 AI/ML Engineer", key="jm_ml", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Machine Learning & AI Engineer"]
                    log_activity("Job description added (AI/ML)", badge="badge-purple", icon="💼")
            with p3:
                if st.button("☁️ Cloud DevOps", key="jm_do", width="stretch"):
                    st.session_state.jd_input_text = SAMPLE_JOB_DESCRIPTIONS["Cloud & DevOps Engineer"]
                    log_activity("Job description added (Cloud DevOps)", badge="badge-purple", icon="💼")

            jd_val = st.text_area(
                "Target Job Description",
                value=st.session_state.jd_input_text,
                height=260,
                placeholder="Paste target role responsibilities, required skills, and qualifications...",
                label_visibility="collapsed",
            )
            st.session_state.jd_input_text = jd_val

            if st.button("⚡ Run Job Match Analysis", key="jm_run_btn", type="primary", width="stretch"):
                execute_matching(st.session_state.resume_text_cache, st.session_state.jd_input_text)

    with jm_right:
        with st.container(border=True):
            st.markdown("### Parsed Job Requirements")
            if st.session_state.jd_input_text and len(st.session_state.jd_input_text.strip()) >= 20:
                jd_info = analyze_job_description(st.session_state.jd_input_text)
                m_a, m_b = st.columns(2)
                m_a.metric("Identified JD Skills", jd_info["total_skills_count"])
                exp_req = jd_info["experience_requirements"].get("estimated_years")
                m_b.metric("Years Requested", f"{exp_req:g}+ yrs" if exp_req else "Not specified")

                if has_resume and jd_info["all_skills"]:
                    cand_sk = set(analyze_resume_profile(st.session_state.resume_text_cache)["skills"]["all_skills"])
                    jd_sk = set(jd_info["all_skills"])
                    overlap = len(cand_sk & jd_sk)
                    cov_est = round((overlap / len(jd_sk)) * 100)
                    render_html(
                        f"""
                        <div class="skill-bar-row" style="margin-top:0.4rem;">
                          <div class="skill-bar-label">Candidate Skill Coverage Preview ({overlap}/{len(jd_sk)} skills)</div>
                          <div class="skill-bar-flex">
                            <div class="skill-bar-track">
                              <div class="skill-bar-fill bar-blue" style="width:{cov_est}%;"></div>
                            </div>
                            <div class="skill-bar-pct">{cov_est}%</div>
                          </div>
                        </div>
                        """
                    )

                req_pills = "".join(
                    f"<span class='skill-pill skill-pill-extra'>{html.escape(s)}</span>"
                    for s in jd_info["required_skills"][:20]
                )
                st.markdown("**Required / Core Skills:**")
                render_html(f"<div>{req_pills}</div>" if req_pills else "<p style='color:#64748B;'>None explicitly detected</p>")

                if jd_info["preferred_skills"]:
                    pref_pills = "".join(
                        f"<span class='skill-pill skill-pill-matched'>{html.escape(s)}</span>"
                        for s in jd_info["preferred_skills"][:12]
                    )
                    st.markdown("**Preferred Skills:**")
                    render_html(f"<div>{pref_pills}</div>")
            else:
                st.info("Paste a job description on the left to inspect extracted skills and requirements.")

    if st.session_state.analysis_results is not None:
        render_full_analysis_dashboard(st.session_state.analysis_results, show_nav_shortcuts=True)


# --------------------------------------------------------------------------
# PAGE 4: REPORTS
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Reports":
    render_html(
        render_page_header_html(
            "📊",
            "Reports & Export Center",
            "Review structured executive reports and download formatted PDF or plain-text summaries.",
            "ReportLab PDF + TXT",
        )
    )

    analysis = st.session_state.analysis_results
    if analysis is None:
        render_html(
            """
            <div class="saas-card" style="text-align:center; padding:2.5rem 1.5rem;">
                <h3>No Analysis Report Ready Yet</h3>
                <p style="color:#64748B; max-width:520px; margin:0.5rem auto 1.25rem auto;">
                    Upload your resume and run an analysis in the Resume Analyzer workspace to generate
                    downloadable TXT and PDF intelligence reports.
                </p>
            </div>
            """
        )
        if st.button("🚀 Go to Resume Analyzer", type="primary"):
            navigate_to("Resume Analyzer")
    else:
        selected_analysis = analysis
        selected_filename = st.session_state.resume_filename
        if len(st.session_state.analysis_history) > 1:
            hist_labels = [
                f"{h['timestamp'].strftime('%H:%M:%S')} — {h['resume_filename']} ({h['overall_score']:.1f}%)"
                for h in st.session_state.analysis_history
            ]
            chosen_idx = st.selectbox(
                "Select Session Report to Preview / Export:",
                range(len(hist_labels)),
                format_func=lambda i: hist_labels[i],
                key="report_history_select",
            )
            chosen_entry = st.session_state.analysis_history[chosen_idx]
            selected_analysis = chosen_entry["analysis"]
            selected_filename = chosen_entry["resume_filename"]

        base_stem = selected_filename.replace(".pdf", "")
        txt_content = generate_txt_report(selected_analysis, filename=selected_filename)

        dl1, dl2 = st.columns(2, gap="medium")
        with dl1:
            if st.download_button(
                label="📄 Download Plain-Text Report (.txt)",
                data=txt_content,
                file_name=f"REXUMA_AI_Report_{base_stem}.txt",
                mime="text/plain",
                width="stretch",
                key="reports_dl_txt",
            ):
                log_activity(f"Downloaded TXT report ({base_stem}.txt)", badge="badge-blue", icon="📄")
        with dl2:
            try:
                pdf_bytes = generate_pdf_report(selected_analysis, filename=selected_filename)
                if st.download_button(
                    label="📑 Download Formatted PDF Report (.pdf)",
                    data=pdf_bytes,
                    file_name=f"REXUMA_AI_Report_{base_stem}.pdf",
                    mime="application/pdf",
                    width="stretch",
                    key="reports_dl_pdf",
                ):
                    log_activity(f"Downloaded PDF report ({base_stem}.pdf)", badge="badge-purple", icon="📑")
            except Exception as exc:
                st.warning(f"PDF report generation error: {exc}")

        render_html("<div style='height:0.5rem;'></div>")

        tab_exec, tab_raw_rep = st.tabs(["📋 Executive Report Preview", "📄 Plain-Text Report (.txt)"])
        with tab_exec:
            prof = selected_analysis["candidate_profile"]
            r_c1, r_c2 = st.columns([1.2, 1], gap="medium")
            with r_c1:
                render_html(
                    f"""
                    <div class="saas-card">
                        <h4 style="margin-bottom:0.5rem;">Candidate Information</h4>
                        <p style="color:#334155; font-size:0.88rem; line-height:1.65; margin-bottom:0;">
                            <b>Name:</b> {html.escape(str(prof.get('candidate_name', 'Not Detected')))}<br/>
                            <b>Email:</b> {html.escape(str(prof.get('email', 'Not Detected')))}<br/>
                            <b>Phone:</b> {html.escape(str(prof.get('phone', 'Not Detected')))}<br/>
                            <b>Source File:</b> {html.escape(selected_filename)}
                        </p>
                    </div>
                    """
                )
            with r_c2:
                cov_v = f"{selected_analysis['skill_coverage_score']:.1f}%" if selected_analysis["skill_coverage_score"] is not None else "N/A"
                render_html(
                    f"""
                    <div class="saas-card" style="background:linear-gradient(135deg,#EFF6FF,#FFFFFF);">
                        <h4 style="margin-bottom:0.45rem;">Overall Compatibility</h4>
                        <div style="font-size:2.2rem; font-weight:800; color:#2563EB; line-height:1.1;">
                            {selected_analysis['overall_match_score']:.1f}%
                        </div>
                        <p style="color:#475569; font-size:0.84rem; margin:0.4rem 0 0 0;">
                            <b>Skill Coverage:</b> {cov_v} &nbsp;|&nbsp;
                            <b>Text Similarity:</b> {selected_analysis['text_similarity_score']:.1f}%
                        </p>
                    </div>
                    """
                )

            st.markdown("#### Skill Analysis")
            render_skill_comparison_cards(selected_analysis)

            st.markdown("#### Strengths & Improvement Recommendations")
            for rec in selected_analysis.get("recommendations", []):
                p_class = "rec-card-high" if rec["priority"] == "High" else ("rec-card-medium" if rec["priority"] == "Medium" else "rec-card-essential")
                b_class = "rec-badge-high" if rec["priority"] == "High" else ("rec-badge-medium" if rec["priority"] == "Medium" else "rec-badge-essential")
                render_html(
                    f"""
                    <div class="rec-card {p_class}">
                        <span class="rec-badge {b_class}">{html.escape(rec['priority'])} • {html.escape(rec['category'])}</span>
                        <h4 style="margin:0.15rem 0 0.3rem 0; font-size:0.98rem;">{html.escape(rec['title'])}</h4>
                        <p style="color:#334155; font-size:0.86rem; margin:0;">{html.escape(rec['description'])}</p>
                    </div>
                    """
                )

        with tab_raw_rep:
            st.code(txt_content, language="text")

    if st.session_state.analysis_history:
        st.markdown("### 🕒 Session Run History")
        hist_rows = [
            {
                "Time": h["timestamp"].strftime("%H:%M:%S"),
                "Resume": h["resume_filename"],
                "Overall Match": f"{h['overall_score']:.1f}%",
                "Skill Coverage": f"{h['skill_coverage']:.1f}%" if h["skill_coverage"] is not None else "N/A",
                "Text Similarity": f"{h['text_similarity']:.1f}%",
                "Matched": h["matched_count"],
                "Missing": h["missing_count"],
            }
            for h in st.session_state.analysis_history
        ]
        st.dataframe(pd.DataFrame(hist_rows), width="stretch")


# --------------------------------------------------------------------------
# PAGE 5: INSIGHTS
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Insights":
    render_html(
        render_page_header_html(
            "💡",
            "Career Insights & Improvement Roadmap",
            "Prioritized skill gap diagnostics, domain strengths, and ethical career guidance.",
            "Actionable Intelligence",
        )
    )

    analysis = st.session_state.analysis_results
    if analysis is None:
        render_html(
            """
            <div class="saas-card" style="text-align:center; padding:2.5rem 1.5rem;">
                <h3>Run an Analysis to Unlock Insights</h3>
                <p style="color:#64748B; max-width:520px; margin:0.5rem auto 1.25rem auto;">
                    Once you analyze a resume against a target job description, REXUMA AI highlights
                    skill gaps, strengths by domain, and honest career recommendations here.
                </p>
            </div>
            """
        )
        if st.button("⚡ Open Resume Analyzer", type="primary"):
            navigate_to("Resume Analyzer")
    else:
        st.markdown("### 🎯 Prioritized Action Plan")
        for r in analysis.get("recommendations", []):
            p_class = "rec-card-high" if r["priority"] == "High" else ("rec-card-medium" if r["priority"] == "Medium" else "rec-card-essential")
            b_class = "rec-badge-high" if r["priority"] == "High" else ("rec-badge-medium" if r["priority"] == "Medium" else "rec-badge-essential")
            render_html(
                f"""
                <div class="rec-card {p_class}">
                    <span class="rec-badge {b_class}">{html.escape(r['priority'])} Priority • {html.escape(r['category'])}</span>
                    <h4 style="margin:0.2rem 0 0.35rem 0; font-size:1.02rem;">{html.escape(r['title'])}</h4>
                    <p style="color:#334155; font-size:0.88rem; line-height:1.5; margin:0;">
                        {html.escape(r['description'])}
                    </p>
                </div>
                """
            )

        st.markdown("### 🧩 Candidate Skills by Domain Category")
        by_cat = analysis["candidate_profile"]["skills"].get("skills_by_category", {})
        if by_cat:
            cat_cols = st.columns(2, gap="medium")
            for idx, (cat_name, sk_list) in enumerate(by_cat.items()):
                with cat_cols[idx % 2]:
                    pills = "".join(f"<span class='skill-pill skill-pill-extra'>{html.escape(s)}</span>" for s in sk_list)
                    render_html(
                        f"""
                        <div class="saas-card">
                            <div style="font-weight:700; color:#0F172A; margin-bottom:0.5rem;">{html.escape(cat_name)} ({len(sk_list)})</div>
                            <div>{pills}</div>
                        </div>
                        """
                    )
        else:
            st.info("No categorized technical skills detected in the resume.")


# --------------------------------------------------------------------------
# PAGE 6: SETTINGS (INCLUDES AUTOMATED 7-SCENARIO VERIFICATION SUITE)
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Settings":
    render_html(
        render_page_header_html(
            "⚙️",
            "Workspace Settings & Diagnostics",
            "Configure profile preferences, reset session data, and run the 7-scenario verification suite.",
            "Preferences & QA",
        )
    )

    s_col1, s_col2 = st.columns(2, gap="large")
    with s_col1:
        with st.container(border=True):
            st.markdown("### 👤 Profile & Upload Preferences")
            new_name = st.text_input("Display Name (Top Bar Greeting)", value=st.session_state.user_name, max_chars=40)
            st.session_state.user_name = new_name.strip() or "Candidate"

            st.caption("Upload Limit: **10 MB** max per text-based PDF (preserved).")
            st.session_state.show_raw_text_default = st.checkbox(
                "Expand extracted raw text preview automatically",
                value=bool(st.session_state.show_raw_text_default),
            )

    with s_col2:
        with st.container(border=True):
            st.markdown("### 🧹 Session Data Management")
            st.write("All resumes and reports are processed strictly in memory and never stored permanently.")
            if st.button("Reset Session & Clear Analysis Data", type="secondary", width="stretch"):
                st.session_state.analysis_results = None
                st.session_state.resume_text_cache = ""
                st.session_state.resume_filename = "Resume.pdf"
                st.session_state.resume_file_meta = None
                st.session_state.jd_input_text = ""
                st.session_state.last_uploaded_sig = None
                st.session_state.activity_log = []
                st.session_state.analysis_history = []
                st.success("Session data cleared.")

    st.markdown("---")
    st.markdown("### 🧪 Automated Test Scenarios Suite")
    st.caption("Verify all 7 mandatory testing scenarios live in one click without external file dependencies.")

    if st.button("▶ Run All 7 Test Scenarios Now", type="primary", width="stretch"):
        test_results = []
        with st.spinner("Executing test suite..."):
            # 1. High Match
            res1 = match_resume_to_job(
                SAMPLE_RESUMES["Senior Full-Stack Developer"],
                SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"],
            )
            s1_pass = res1["overall_match_score"] >= 70.0 and (res1["skill_coverage_score"] or 0.0) >= 80.0
            test_results.append({
                "Scenario": "1. High Match Resume",
                "Input": "Senior Full-Stack Dev vs Full-Stack JD",
                "Overall Score": f"{res1['overall_match_score']:.1f}%",
                "Skill Coverage": f"{res1['skill_coverage_score']:.1f}%" if res1["skill_coverage_score"] is not None else "N/A",
                "Matched Skills": len(res1["matched_skills"]),
                "Missing Skills": len(res1["missing_skills"]),
                "Result": "PASS" if s1_pass else "FAIL",
                "Details": (
                    f"High compatibility verified (>= 70%: {res1['overall_match_score']:.1f}%)"
                    if s1_pass
                    else f"Expected overall >= 70%, got {res1['overall_match_score']:.1f}%"
                ),
            })

            # 2. Moderate Match
            res2 = match_resume_to_job(
                SAMPLE_RESUMES["AI & Data Science Specialist"],
                SAMPLE_JOB_DESCRIPTIONS["Senior Full-Stack Engineer"],
            )
            s2_pass = 15.0 <= res2["overall_match_score"] <= 65.0
            test_results.append({
                "Scenario": "2. Moderate Match Resume",
                "Input": "AI Specialist vs Full-Stack JD",
                "Overall Score": f"{res2['overall_match_score']:.1f}%",
                "Skill Coverage": f"{res2['skill_coverage_score']:.1f}%" if res2["skill_coverage_score"] is not None else "N/A",
                "Matched Skills": len(res2["matched_skills"]),
                "Missing Skills": len(res2["missing_skills"]),
                "Result": "PASS" if s2_pass else "FAIL",
                "Details": (
                    f"Partial overlap verified (15-65%: {res2['overall_match_score']:.1f}%)"
                    if s2_pass
                    else f"Expected 15-65%, got {res2['overall_match_score']:.1f}%"
                ),
            })

            # 3. Low Match
            res3 = match_resume_to_job(
                SAMPLE_RESUMES["Junior Web Developer"],
                SAMPLE_JOB_DESCRIPTIONS["Machine Learning & AI Engineer"],
            )
            s3_pass = res3["overall_match_score"] < 35.0
            test_results.append({
                "Scenario": "3. Low Match Resume",
                "Input": "Junior Web Dev vs Senior ML JD",
                "Overall Score": f"{res3['overall_match_score']:.1f}%",
                "Skill Coverage": f"{res3['skill_coverage_score']:.1f}%" if res3["skill_coverage_score"] is not None else "N/A",
                "Matched Skills": len(res3["matched_skills"]),
                "Missing Skills": len(res3["missing_skills"]),
                "Result": "PASS" if s3_pass else "FAIL",
                "Details": (
                    f"Low alignment verified (< 35%: {res3['overall_match_score']:.1f}%)"
                    if s3_pass
                    else f"Expected < 35%, got {res3['overall_match_score']:.1f}%"
                ),
            })

            # 4. Invalid PDF
            invalid_pdf_data = b"This is plain raw text, not a valid PDF header format"
            pdf_err_res = extract_text_from_pdf(invalid_pdf_data)
            s4_pass = (not pdf_err_res["success"]) and bool(pdf_err_res.get("error"))
            test_results.append({
                "Scenario": "4. Invalid PDF Handling",
                "Input": "Corrupted non-PDF binary payload",
                "Overall Score": "N/A",
                "Skill Coverage": "N/A",
                "Matched Skills": 0,
                "Missing Skills": 0,
                "Result": "PASS" if s4_pass else "FAIL",
                "Details": (
                    f"Caught safely: {pdf_err_res['error']}"
                    if s4_pass
                    else "Invalid PDF payload was not rejected cleanly"
                ),
            })

            # 5. Empty JD
            empty_jd_res = match_resume_to_job(SAMPLE_RESUMES["Senior Full-Stack Developer"], "")
            s5_pass = empty_jd_res["overall_match_score"] == 0.0 and (not empty_jd_res["has_jd_skills"])
            test_results.append({
                "Scenario": "5. Empty Job Description",
                "Input": "Valid resume vs Empty JD string",
                "Overall Score": f"{empty_jd_res['overall_match_score']:.1f}%",
                "Skill Coverage": "N/A",
                "Matched Skills": len(empty_jd_res["matched_skills"]),
                "Missing Skills": 0,
                "Result": "PASS" if s5_pass else "FAIL",
                "Details": (
                    "Safe default 0.0% match returned with no crash"
                    if s5_pass
                    else f"Unexpected empty JD result: {empty_jd_res['overall_match_score']:.1f}%"
                ),
            })

            # 6. Scanned / Zero-text 1-page PDF (generated in-memory via ReportLab)
            scanned_buf = io.BytesIO()
            scanned_doc = SimpleDocTemplate(scanned_buf, pagesize=letter)
            scanned_doc.build([Spacer(1, 100)])
            scanned_res = extract_text_from_pdf(scanned_buf.getvalue())
            s6_pass = (not scanned_res["success"]) and (scanned_res.get("is_scanned") is True) and bool(scanned_res.get("error"))
            test_results.append({
                "Scenario": "6. Scanned / Empty PDF",
                "Input": "1-page PDF with 0 extractable characters",
                "Overall Score": "N/A",
                "Skill Coverage": "N/A",
                "Matched Skills": 0,
                "Missing Skills": 0,
                "Result": "PASS" if s6_pass else "FAIL",
                "Details": (
                    f"is_scanned=True ({scanned_res['num_pages']} page, OCR notice returned)"
                    if s6_pass
                    else f"Expected is_scanned=True, got is_scanned={scanned_res.get('is_scanned')} ({scanned_res.get('error')})"
                ),
            })

            # 7. JD With No Technical Skills
            generic_jd = "We are seeking a dynamic, enthusiastic professional to join our team and contribute to daily operations."
            res7 = match_resume_to_job(SAMPLE_RESUMES["Senior Full-Stack Developer"], generic_jd)
            s7_pass = (not res7["has_jd_skills"]) and (res7["skill_coverage_score"] is None)
            test_results.append({
                "Scenario": "7. JD With No Technical Skills",
                "Input": "Valid resume vs Generic non-technical JD",
                "Overall Score": f"{res7['overall_match_score']:.1f}%",
                "Skill Coverage": "N/A",
                "Matched Skills": 0,
                "Missing Skills": 0,
                "Result": "PASS" if s7_pass else "FAIL",
                "Details": (
                    "has_jd_skills=False; divide-by-zero avoided via TF-IDF fallback"
                    if s7_pass
                    else "Expected has_jd_skills=False and skill_coverage_score=None"
                ),
            })

        total_tests = len(test_results)
        passed_tests = sum(1 for r in test_results if r["Result"] == "PASS")
        failed_tests = sum(1 for r in test_results if r["Result"] == "FAIL")
        check_tests = sum(1 for r in test_results if r["Result"] == "CHECK")

        if failed_tests > 0:
            st.error(
                f"Tests failed: {failed_tests} failed, {passed_tests} passed, "
                f"{check_tests} manual verification required (Total: {total_tests})."
            )
        elif check_tests > 0:
            st.warning(
                f"Manual verification required: {check_tests} check(s) pending, "
                f"{passed_tests} passed, 0 failed (Total: {total_tests})."
            )
        else:
            st.success(
                f"All tests passed: {passed_tests} of {total_tests} scenarios passed "
                f"(0 failed, 0 manual verification required)."
            )

        tm1, tm2, tm3, tm4 = st.columns(4)
        tm1.metric("Total Scenarios", total_tests)
        tm2.metric("Passed", passed_tests)
        tm3.metric("Failed", failed_tests)
        tm4.metric("Manual Verification", check_tests)

        render_html(render_test_results_table_html(test_results))


# --------------------------------------------------------------------------
# PAGE 7: ABOUT (SCORING & METHODOLOGY)
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "About":
    render_html(
        render_page_header_html(
            "ℹ️",
            "About REXUMA AI & Scoring Methodology",
            "Founder profile, NEXORYTH mission, and transparent dual-component NLP architecture.",
            "Team NEXORYTH",
        )
    )

    st.markdown("### 👤 Founder Profile")
    render_html(render_founder_profile_html(ASSETS_DIR))

    render_html(
        """
        <div class="saas-card">
            <h3 style="margin-bottom:0.5rem;">The REXUMA AI Philosophy</h3>
            <p style="color:#334155; font-size:0.92rem; line-height:1.6; margin-bottom:0;">
                Most commercial Applicant Tracking Systems (ATS) operate as black boxes, leaving applicants
                uncertain why they were screened out. <b>REXUMA AI</b>, built by <b>NEXORYTH</b>
                (<i>"From Resume to Opportunity."</i>), delivers transparent, reproducible resume intelligence
                combining domain skill ontology extraction with Scikit-Learn TF-IDF vectorization.
            </p>
        </div>
        """
    )

    with st.container(border=True):
        st.markdown("### 1. Dual-Component Scoring Formula")
        st.latex(r"\text{Skill Coverage Score} = \left( \frac{\text{Matched Required Skills}}{\text{Total Required Skills in Job}} \right) \times 100")
        st.latex(r"\text{Text Similarity Score} = \text{Cosine Similarity}(\vec{v}_{\text{resume}}, \vec{v}_{\text{job}}) \times 100")
        st.latex(r"\text{Overall Compatibility Score} = (0.70 \times \text{Skill Coverage Score}) + (0.30 \times \text{Text Similarity Score})")

    col_m1, col_m2 = st.columns(2, gap="medium")
    with col_m1:
        render_html(
            """
            <div class="saas-card">
                <h4 style="color:#2563EB; margin-bottom:0.45rem;">Why 70% Skill Coverage?</h4>
                <p style="color:#334155; font-size:0.88rem; line-height:1.55; margin-bottom:0;">
                    In technical recruitment, core technical qualifications (e.g. Python, Docker, React, AWS)
                    are key prerequisites. Weighting verified competencies ensures candidates holding the core stack
                    are fairly rewarded.
                </p>
            </div>
            """
        )
    with col_m2:
        render_html(
            """
            <div class="saas-card">
                <h4 style="color:#7C3AED; margin-bottom:0.45rem;">Why 30% Text Similarity?</h4>
                <p style="color:#334155; font-size:0.88rem; line-height:1.55; margin-bottom:0;">
                    TF-IDF n-gram vectorization captures broader context: architectural terminology, seniority phrasing,
                    and domain vocabulary beyond isolated keyword matching.
                </p>
            </div>
            """
        )

    render_html(
        """
        <div class="saas-card">
            <h4>2. Edge Case Handling & Disclaimer</h4>
            <ul style="color:#334155; font-size:0.88rem; line-height:1.6; margin-bottom:0;">
                <li><b>Empty or Scanned PDF:</b> Detected via character density (&lt;25 alphanumeric characters) with a clear OCR notice.</li>
                <li><b>Job Description Without Recognized Skills:</b> Avoids divide-by-zero errors and safely falls back to pure TF-IDF similarity.</li>
                <li><b>Educational Purpose:</b> Scores are algorithmic heuristics and do not represent official corporate ATS decisions or hiring guarantees.</li>
            </ul>
        </div>
        """
    )


# --------------------------------------------------------------------------
# PAGE 8: HELP & SUPPORT
# --------------------------------------------------------------------------
elif st.session_state.nav_page == "Help & Support":
    render_html(
        render_page_header_html(
            "🎧",
            "Help & Support",
            "Quick start guide, troubleshooting tips, and privacy practices for REXUMA AI.",
            "User Guide & FAQ",
        )
    )

    h1, h2 = st.columns(2, gap="large")
    with h1:
        render_html(
            """
            <div class="saas-card">
                <h4>How to Use REXUMA AI (4 Steps)</h4>
                <ol style="color:#334155; font-size:0.9rem; line-height:1.7;">
                    <li>Open <b>Resume Analyzer</b> and upload a text-based PDF resume (or choose a built-in sample).</li>
                    <li>Paste your target job description or select a preset role in <b>Resume Analyzer</b> or <b>Job Matching</b>.</li>
                    <li>Click <b>Run Intelligent Analysis</b> to compute your compatibility score and skill gaps.</li>
                    <li>Review <b>Insights</b> for recommendations and export PDF/TXT summaries in <b>Reports</b>.</li>
                </ol>
            </div>
            """
        )
    with h2:
        render_html(
            """
            <div class="saas-card">
                <h4>Frequently Asked Questions</h4>
                <p style="color:#334155; font-size:0.88rem; line-height:1.6;">
                    <b>Why did my PDF say "scanned image"?</b><br/>
                    Image-only or flattened PDFs do not contain selectable text. Export your resume directly from Word,
                    Google Docs, or LaTeX as a standard text PDF.<br/><br/>
                    <b>Are my resumes saved on a server?</b><br/>
                    No. PDFs are parsed in memory during your active session and are not written to disk or shared externally.
                </p>
            </div>
            """
        )

    render_html(
        """
        <div class="saas-card" style="background:#EFF6FF; border-color:#BFDBFE;">
            <b>Product:</b> REXUMA AI &nbsp;|&nbsp;
            <b>Development Team:</b> NEXORYTH &nbsp;|&nbsp;
            <b>Tagline:</b> <i>From Resume to Opportunity.</i>
        </div>
        """
    )
