"""
REXUMA AI - Reusable UI Components & Visual Helpers (3.0)
Development Team: NEXORYTH
Tagline: From Resume to Opportunity.
"""

import base64
import html
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional
import streamlit as st


# --------------------------------------------------------------------------
# SAFE HTML / SVG RENDERING HELPERS
# --------------------------------------------------------------------------

def clean_html(markup: str) -> str:
    """
    Flattens multiline HTML/SVG strings by stripping leading/trailing line
    whitespace and removing blank lines so HTML blocks never trigger Markdown
    code-block (<pre><code>) parsing.
    """
    lines = [line.strip() for line in markup.splitlines() if line.strip()]
    return " ".join(lines)


def render_html(markup: str) -> None:
    """
    Renders sanitized, flattened HTML directly without Markdown code-block side effects.
    Uses st.markdown(clean_html(...), unsafe_allow_html=True) so CSS classes and
    base64 vector <img> tags render reliably across all Streamlit containers.
    """
    st.markdown(clean_html(markup), unsafe_allow_html=True)


def svg_to_img(svg_markup: str, alt: str = "", style: str = "") -> str:
    """Encodes an SVG string into an inline <img> data URI (immune to DOMPurify SVG stripping)."""
    compact_svg = clean_html(svg_markup)
    b64 = base64.b64encode(compact_svg.encode("utf-8")).decode("ascii")
    safe_alt = html.escape(alt)
    style_attr = f' style="{style}"' if style else ""
    return f'<img src="data:image/svg+xml;base64,{b64}" alt="{safe_alt}"{style_attr}/>'


def build_sidebar_brand_html(icon_path: Path) -> str:
    """
    Builds the sidebar REXUMA AI branding block using the actual rexuma_icon.png
    asset (base64 data URI) with a crisp vector fallback.
    """
    if icon_path.exists():
        b64 = base64.b64encode(icon_path.read_bytes()).decode("ascii")
        logo_el = (
            f'<img src="data:image/png;base64,{b64}" alt="REXUMA AI Logo" '
            'style="width:68px; height:68px; border-radius:16px; object-fit:cover; '
            'display:block; margin:0 auto 0.45rem auto; '
            'border:1px solid rgba(96,165,250,0.45); '
            'box-shadow:0 8px 22px rgba(37,99,235,0.35);"/>'
        )
    else:
        logo_el = SIDEBAR_LOGO_IMG

    return clean_html(
        f"""
        <div class="sidebar-brand">
          {logo_el}
          <div class="sidebar-brand-title">REXUMA AI</div>
          <div class="sidebar-brand-sub">From Resume to Opportunity.</div>
          <span class="sidebar-edition-pill">SaaS Platform v3.0</span>
        </div>
        """
    )


# --------------------------------------------------------------------------
# INLINE VECTOR ILLUSTRATIONS & ICONS (ENCODED AS SAFE DATA-URI SVG IMAGES)
# --------------------------------------------------------------------------

_SIDEBAR_LOGO_SVG = """
<svg width="54" height="44" viewBox="0 0 64 52" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="logoGrad" x1="8" y1="6" x2="54" y2="48" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="55%" stop-color="#3B82F6"/>
      <stop offset="100%" stop-color="#6366F1"/>
    </linearGradient>
  </defs>
  <path d="M14 10H33C41.5 10 46 14.2 46 21C46 26.2 42.8 29.8 37.8 31.2L47 44H36.8L28.8 32.2H22.5V44H14V10ZM22.5 17.5V25.5H32.2C35.8 25.5 37.8 23.8 37.8 21.4C37.8 19.1 35.8 17.5 32.2 17.5H22.5Z" fill="url(#logoGrad)"/>
  <path d="M51 7L52.9 12.1L58 14L52.9 15.9L51 21L49.1 15.9L44 14L49.1 12.1L51 7Z" fill="#FACC15"/>
</svg>
"""
SIDEBAR_LOGO_IMG = svg_to_img(_SIDEBAR_LOGO_SVG, alt="REXUMA AI", style="width:54px;height:44px;display:block;margin:0 auto;")

_SIDEBAR_ROCKET_SVG = """
<svg width="56" height="56" viewBox="0 0 64 64" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="rocketBody" x1="18" y1="10" x2="48" y2="46" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#BFDBFE"/>
    </linearGradient>
    <linearGradient id="rocketFlame" x1="16" y1="42" x2="8" y2="56" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#F59E0B"/>
      <stop offset="100%" stop-color="#EF4444"/>
    </linearGradient>
  </defs>
  <path d="M16 40C10 43 9 53 9 53C9 53 19 52 22 46L16 40Z" fill="url(#rocketFlame)"/>
  <path d="M22 30L12 32L18 40L24 38L22 30Z" fill="#7C3AED"/>
  <path d="M34 42L32 52L24 46L26 40L34 42Z" fill="#7C3AED"/>
  <path d="M49 13C40 13 30 19 23 28L36 41C45 34 51 24 51 15C51 13.8 50.2 13 49 13Z" fill="url(#rocketBody)"/>
  <path d="M49 13C45 13 41 14 38 16L48 26C50 23 51 19 51 15C51 13.8 50.2 13 49 13Z" fill="#EC4899"/>
  <circle cx="37" cy="27" r="5" fill="#1D4ED8" stroke="#38BDF8" stroke-width="2"/>
  <circle cx="17" cy="18" r="2" fill="#38BDF8"/>
  <circle cx="53" cy="39" r="1.8" fill="#A78BFA"/>
</svg>
"""
SIDEBAR_ROCKET_SVG = svg_to_img(_SIDEBAR_ROCKET_SVG, alt="Rocket", style="width:54px;height:54px;display:block;margin:0 auto;")

_HERO_ILLUSTRATION_SVG = """
<svg viewBox="0 0 430 220" width="430" height="220" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="chipBg" x1="165" y1="65" x2="245" y2="145" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#1E3A8A"/>
      <stop offset="100%" stop-color="#0F172A"/>
    </linearGradient>
    <linearGradient id="caseGrad" x1="255" y1="108" x2="325" y2="188" gradientUnits="userSpaceOnUse">
      <stop offset="0%" stop-color="#60A5FA"/>
      <stop offset="100%" stop-color="#4F46E5"/>
    </linearGradient>
  </defs>
  <g stroke="#38BDF8" stroke-opacity="0.7" stroke-width="1.8" stroke-linecap="round">
    <path d="M180 72V44M198 72V38M216 72V44"/>
    <path d="M180 144V174M198 144V180M216 144V174"/>
    <path d="M162 90H136M162 108H128M162 126H136"/>
    <path d="M234 90H262M234 108H268M234 126H262"/>
  </g>
  <g fill="#38BDF8">
    <circle cx="180" cy="42" r="3"/><circle cx="198" cy="36" r="3"/><circle cx="216" cy="42" r="3"/>
    <circle cx="180" cy="176" r="3"/><circle cx="198" cy="182" r="3"/><circle cx="216" cy="176" r="3"/>
    <circle cx="126" cy="108" r="3"/>
  </g>
  <g transform="rotate(-7 85 110)">
    <rect x="26" y="24" width="122" height="164" rx="12" fill="#FFFFFF" fill-opacity="0.97"/>
    <text x="45" y="47" fill="#1E3A8A" font-family="Arial, sans-serif" font-size="13" font-weight="800" letter-spacing="1">RESUME</text>
    <rect x="40" y="60" width="38" height="44" rx="6" fill="#DBEAFE"/>
    <circle cx="59" cy="75" r="8" fill="#1D4ED8"/>
    <path d="M46 97C46 90 52 86 59 86C66 86 72 90 72 97" fill="#1D4ED8"/>
    <rect x="86" y="64" width="46" height="6" rx="3" fill="#93C5FD"/>
    <rect x="86" y="77" width="38" height="5" rx="2.5" fill="#CBD5E1"/>
    <rect x="86" y="89" width="42" height="5" rx="2.5" fill="#CBD5E1"/>
    <rect x="40" y="118" width="90" height="6" rx="3" fill="#93C5FD"/>
    <rect x="40" y="132" width="78" height="5" rx="2.5" fill="#CBD5E1"/>
    <rect x="40" y="145" width="86" height="5" rx="2.5" fill="#CBD5E1"/>
    <rect x="40" y="158" width="64" height="5" rx="2.5" fill="#CBD5E1"/>
  </g>
  <rect x="162" y="72" width="72" height="72" rx="14" fill="url(#chipBg)" stroke="#38BDF8" stroke-width="2.5"/>
  <text x="198" y="116" text-anchor="middle" fill="#FFFFFF" font-family="Arial, sans-serif" font-size="24" font-weight="800">AI</text>
  <rect x="272" y="96" width="26" height="14" rx="5" stroke="#93C5FD" stroke-width="4.5"/>
  <rect x="248" y="108" width="74" height="66" rx="13" fill="url(#caseGrad)" stroke="#93C5FD" stroke-opacity="0.45" stroke-width="1.5"/>
  <path d="M248 130C268 140 302 140 322 130" stroke="#DBEAFE" stroke-opacity="0.7" stroke-width="2"/>
  <rect x="280" y="128" width="10" height="12" rx="3" fill="#E0E7FF"/>
  <text x="366" y="78" text-anchor="middle" fill="#FFFFFF" font-family="Georgia, serif" font-style="italic" font-size="16" font-weight="600">From Resume</text>
  <text x="366" y="100" text-anchor="middle" fill="#E0F2FE" font-family="Georgia, serif" font-style="italic" font-size="16" font-weight="600">to Opportunity.</text>
  <path d="M352 148L355 155L362 158L355 161L352 168L349 161L342 158L349 155L352 148Z" fill="#BAE6FD" fill-opacity="0.85"/>
  <circle cx="388" cy="134" r="2.5" fill="#93C5FD"/>
</svg>
"""
HERO_ILLUSTRATION_SVG = f'<div class="hero-svg-wrap">{svg_to_img(_HERO_ILLUSTRATION_SVG, alt="REXUMA AI Resume Intelligence", style="width:100%;max-width:430px;height:auto;display:block;margin-left:auto;")}</div>'

_PROMO_TARGET_SVG = """
<svg width="84" height="84" viewBox="0 0 96 96" fill="none" xmlns="http://www.w3.org/2000/svg">
  <circle cx="46" cy="50" r="34" fill="#FFFFFF" fill-opacity="0.18"/>
  <circle cx="46" cy="50" r="27" fill="#3B82F6" stroke="#FFFFFF" stroke-width="5"/>
  <circle cx="46" cy="50" r="16" fill="#FFFFFF"/>
  <circle cx="46" cy="50" r="8" fill="#2563EB"/>
  <path d="M74 20L46 48" stroke="#F43F5E" stroke-width="5" stroke-linecap="round"/>
  <path d="M68 18L76 18L76 26L68 26Z" fill="#38BDF8"/>
  <path d="M76 18L84 12L80 22L88 24L76 26Z" fill="#A855F7"/>
</svg>
"""
PROMO_TARGET_SVG = svg_to_img(_PROMO_TARGET_SVG, alt="Target", style="width:82px;height:82px;display:block;margin:0 auto;")

_WF_ICON_UPLOAD = svg_to_img(
    '<svg width="26" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>',
    alt="Upload", style="width:26px;height:22px;display:block;"
)
_WF_ICON_JD = svg_to_img(
    '<svg width="26" height="22" viewBox="0 0 24 24" fill="none" stroke="#2563EB" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg>',
    alt="Job", style="width:26px;height:22px;display:block;"
)
_WF_ICON_RUN = svg_to_img(
    '<svg width="26" height="22" viewBox="0 0 24 24" fill="none" stroke="#4F46E5" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
    alt="Analyze", style="width:26px;height:22px;display:block;"
)
_WF_ICON_RES = svg_to_img(
    '<svg width="26" height="22" viewBox="0 0 24 24" fill="none" stroke="#7C3AED" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" xmlns="http://www.w3.org/2000/svg"><line x1="18" y1="20" x2="18" y2="10"/><line x1="12" y1="20" x2="12" y2="4"/><line x1="6" y1="20" x2="6" y2="14"/></svg>',
    alt="Results", style="width:26px;height:22px;display:block;"
)


# --------------------------------------------------------------------------
# REAL DATA ADAPTER FOR DASHBOARD CARDS
# --------------------------------------------------------------------------

def compute_dashboard_metrics(analysis: Optional[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Computes truthful dashboard card data strictly from real match_resume_to_job() output.
    Returns an explicit awaiting-analysis state when analysis is None.
    """
    if analysis is None:
        return {
            "has_analysis": False,
            "overall_score": None,
            "skill_coverage": None,
            "text_similarity": None,
            "matched_count": 0,
            "missing_count": 0,
            "extra_count": 0,
            "status_label": "Awaiting Analysis",
            "status_class": "pill-neutral",
            "bars": [
                {"label": "Technical Skills", "pct": 0, "display": "—", "color": "bar-muted"},
                {"label": "Soft Skills", "pct": 0, "display": "—", "color": "bar-muted"},
                {"label": "Experience", "pct": 0, "display": "—", "color": "bar-muted"},
                {"label": "Education", "pct": 0, "display": "—", "color": "bar-muted"},
            ],
            "insights": [
                {"badge": "badge-blue", "icon": "1", "text": "Upload a text-based PDF resume or pick a sample in Resume Analyzer."},
                {"badge": "badge-purple", "icon": "2", "text": "Paste a target Job Description or load a preset role in Job Matching."},
                {"badge": "badge-green", "icon": "✓", "text": "Run analysis to view real match scores, skill gaps & PDF reports."},
            ],
            "actions": [
                "Upload your PDF resume in Resume Analyzer",
                "Paste or select a target Job Description",
                "Run Intelligent Analysis to unlock tailored actions",
            ],
        }

    overall = float(analysis["overall_match_score"])
    if overall >= 70:
        status_label, status_class = "Excellent Match!", "pill-success"
    elif overall >= 45:
        status_label, status_class = "Moderate Match", "pill-warning"
    else:
        status_label, status_class = "Low Alignment", "pill-danger"

    profile = analysis["candidate_profile"]
    jd = analysis["jd_analysis"]

    res_tech = set(profile["skills"]["technical_skills"])
    jd_tech = set(jd["technical_skills"])
    if jd_tech:
        tech_pct = round((len(res_tech & jd_tech) / len(jd_tech)) * 100)
        tech_disp = f"{tech_pct}%"
    else:
        tech_pct, tech_disp = 0, "N/A"

    res_soft = set(profile["skills"]["soft_skills"])
    jd_soft = set(jd["soft_skills"])
    if jd_soft:
        soft_pct = round((len(res_soft & jd_soft) / len(jd_soft)) * 100)
        soft_disp = f"{soft_pct}%"
    else:
        soft_pct, soft_disp = 0, "N/A"

    jd_years = jd["experience_requirements"].get("estimated_years")
    cand_years = profile["experience"].get("estimated_years")
    if jd_years is not None and jd_years > 0:
        if cand_years is not None:
            exp_pct = min(100, round((cand_years / jd_years) * 100))
            exp_disp = f"{exp_pct}%"
        else:
            exp_pct, exp_disp = 0, "0%"
        exp_label = "Experience"
    else:
        exp_pct = round(analysis["text_similarity_score"])
        exp_disp = f"{exp_pct}%"
        exp_label = "Context Alignment"

    jd_edu = jd.get("education_requirements", [])
    cand_edu = profile.get("education", [])
    if jd_edu:
        jd_degrees = {e["degree"] for e in jd_edu}
        cand_degrees = {e["degree"] for e in cand_edu}
        jd_fields = {e["field"] for e in jd_edu if e["field"] != "General / Unspecified"}
        cand_fields = {e["field"] for e in cand_edu if e["field"] != "General / Unspecified"}
        if (jd_degrees & cand_degrees) or (jd_fields & cand_fields):
            edu_pct, edu_disp = 100, "100%"
        elif cand_edu:
            edu_pct, edu_disp = 75, "75%"
        else:
            edu_pct, edu_disp = 0, "0%"
    else:
        edu_pct = 100 if cand_edu else 0
        edu_disp = "100%" if cand_edu else "N/A"

    bars = [
        {"label": "Technical Skills", "pct": tech_pct, "display": tech_disp, "color": "bar-blue"},
        {"label": "Soft Skills", "pct": soft_pct, "display": soft_disp, "color": "bar-violet"},
        {"label": exp_label, "pct": exp_pct, "display": exp_disp, "color": "bar-cyan"},
        {"label": "Education", "pct": edu_pct, "display": edu_disp, "color": "bar-indigo"},
    ]

    matched_cnt = analysis["matched_skills_count"]
    missing_cnt = analysis["missing_skills_count"]
    extra_cnt = len(analysis.get("additional_skills", []))
    total_req = analysis["total_required_skills"]
    missing = analysis["missing_skills"]
    text_sim = analysis["text_similarity_score"]
    cov_score = analysis["skill_coverage_score"]

    insights: List[Dict[str, str]] = []
    if total_req > 0 and cov_score is not None:
        insights.append({
            "badge": "badge-green",
            "icon": "✓",
            "text": f"Matched {matched_cnt} of {total_req} required job skills ({cov_score:.0f}% coverage)."
        })
    else:
        insights.append({
            "badge": "badge-green",
            "icon": "✓",
            "text": f"Evaluated using pure TF-IDF text similarity ({text_sim:.1f}%)."
        })

    if missing:
        top_gaps = ", ".join(html.escape(s) for s in missing[:3])
        insights.append({
            "badge": "badge-blue",
            "icon": "i",
            "text": f"Top missing skills to address: {top_gaps}."
        })
    else:
        insights.append({
            "badge": "badge-blue",
            "icon": "i",
            "text": f"Zero detected skill gaps; TF-IDF textual similarity is {text_sim:.1f}%."
        })

    if overall >= 70:
        align_msg = "Your resume is strongly aligned with the target job requirements."
    elif overall >= 45:
        align_msg = "Moderate alignment — closing missing skill gaps can raise your match score."
    else:
        align_msg = "Low alignment — consider roles matching your core stack or building target skills."

    insights.append({
        "badge": "badge-purple",
        "icon": "★",
        "text": align_msg
    })

    recs = analysis.get("recommendations", [])
    actions = [html.escape(r["title"]) for r in recs[:3]] if recs else ["Review extracted skills and tailor bullet points"]

    return {
        "has_analysis": True,
        "overall_score": overall,
        "skill_coverage": cov_score,
        "text_similarity": text_sim,
        "matched_count": matched_cnt,
        "missing_count": missing_cnt,
        "extra_count": extra_cnt,
        "status_label": status_label,
        "status_class": status_class,
        "bars": bars,
        "insights": insights,
        "actions": actions,
    }


def format_relative_time(ts: datetime) -> str:
    """Formats a timestamp as a concise human-readable relative label."""
    delta = max(0, int((datetime.now() - ts).total_seconds()))
    if delta < 60:
        return "Just now"
    mins = delta // 60
    if mins < 60:
        return f"{mins} min ago"
    hrs = mins // 60
    return f"{hrs} hr ago"


# --------------------------------------------------------------------------
# HTML RENDERERS (ALL FLATTENED VIA clean_html)
# --------------------------------------------------------------------------

def render_page_header_html(icon: str, title: str, subtitle: str, badge: str) -> str:
    """Returns a unified SaaS subpage header banner."""
    return clean_html(
        f"""
        <div class="page-header-card">
          <div class="page-header-left">
            <div class="page-header-icon">{icon}</div>
            <div>
              <div class="page-header-title">{html.escape(title)}</div>
              <div class="page-header-sub">{html.escape(subtitle)}</div>
            </div>
          </div>
          <div class="page-header-badge">{html.escape(badge)}</div>
        </div>
        """
    )


def render_score_donut_html(
    score: Optional[float],
    status_label: str,
    status_class: str,
    skill_coverage: Optional[float] = None,
    text_similarity: Optional[float] = None,
) -> str:
    """Returns crisp SVG-data-URI ring gauge HTML plus 2-stat sub-row."""
    radius = 56
    circumference = 2 * 3.14159265 * radius
    pct = max(0.0, min(100.0, score)) if score is not None else 0.0
    dash_offset = circumference * (1.0 - pct / 100.0)
    score_text = f"{round(pct)}%" if score is not None else "--%"
    stroke_attr = "url(#rexumaRingGrad)" if score is not None else "#CBD5E1"
    check_prefix = "✓ " if status_class == "pill-success" else ("• " if score is None else "")

    cov_txt = f"{skill_coverage:.0f}%" if skill_coverage is not None else ("N/A" if score is not None else "—")
    sim_txt = f"{text_similarity:.0f}%" if text_similarity is not None else "—"

    ring_svg = f"""
    <svg width="142" height="142" viewBox="0 0 150 150" xmlns="http://www.w3.org/2000/svg">
      <defs>
        <linearGradient id="rexumaRingGrad" x1="0%" y1="0%" x2="100%" y2="100%">
          <stop offset="0%" stop-color="#22D3EE"/>
          <stop offset="50%" stop-color="#3B82F6"/>
          <stop offset="100%" stop-color="#7C3AED"/>
        </linearGradient>
      </defs>
      <circle cx="75" cy="75" r="{radius}" fill="none" stroke="#EDF2F7" stroke-width="13"/>
      <circle cx="75" cy="75" r="{radius}" fill="none"
              stroke="{stroke_attr}" stroke-width="13" stroke-linecap="round"
              stroke-dasharray="{circumference:.2f}" stroke-dashoffset="{dash_offset:.2f}"
              transform="rotate(-90 75 75)"/>
      <text x="75" y="74" text-anchor="middle" fill="#0F172A"
            font-family="Arial, sans-serif" font-size="30" font-weight="800">{score_text}</text>
      <text x="75" y="95" text-anchor="middle" fill="#64748B"
            font-family="Arial, sans-serif" font-size="11.5" font-weight="600">Match Score</text>
    </svg>
    """
    ring_img = svg_to_img(ring_svg, alt=f"Match Score {score_text}", style="width:142px;height:142px;display:block;")

    return clean_html(
        f"""
        <div class="score-ring-wrap">
          {ring_img}
          <div class="score-status-pill {status_class}">{check_prefix}{html.escape(status_label)}</div>
          <div class="score-mini-row">
            <div class="score-mini-chip">Skill Coverage<b>{cov_txt}</b></div>
            <div class="score-mini-chip">Text Similarity<b>{sim_txt}</b></div>
          </div>
        </div>
        """
    )


def render_skill_bars_html(
    bars: List[Dict[str, Any]],
    has_analysis: bool = False,
    matched_count: int = 0,
    missing_count: int = 0,
    extra_count: int = 0,
) -> str:
    """Returns HTML for the 4 horizontal progress bars plus matched/missing indicator strip."""
    rows_html = []
    for b in bars:
        pct_width = max(0, min(100, int(b["pct"])))
        fill_cls = b["color"] if pct_width > 0 else "bar-muted"
        rows_html.append(
            clean_html(
                f"""
                <div class="skill-bar-row">
                  <div class="skill-bar-label">{html.escape(b['label'])}</div>
                  <div class="skill-bar-flex">
                    <div class="skill-bar-track">
                      <div class="skill-bar-fill {fill_cls}" style="width:{pct_width}%;"></div>
                    </div>
                    <div class="skill-bar-pct">{html.escape(str(b['display']))}</div>
                  </div>
                </div>
                """
            )
        )

    if has_analysis:
        rows_html.append(
            clean_html(
                f"""
                <div class="skill-summary-strip">
                  <span class="mini-pill mini-pill-green">✓ {matched_count} Matched</span>
                  <span class="mini-pill mini-pill-rose">⚠ {missing_count} Missing</span>
                  <span class="mini-pill mini-pill-blue">⚡ {extra_count} Extra</span>
                </div>
                """
            )
        )
    return "".join(rows_html)


def render_insights_html(insights: List[Dict[str, str]]) -> str:
    """Returns HTML for the Key Insights card items."""
    items = []
    for ins in insights:
        items.append(
            clean_html(
                f"""
                <div class="insight-item">
                  <div class="insight-badge {ins['badge']}">{html.escape(ins['icon'])}</div>
                  <div class="insight-text">{ins['text']}</div>
                </div>
                """
            )
        )
    return "".join(items)


def render_activity_html(activity_log: List[Dict[str, Any]]) -> str:
    """Returns HTML for real session recent activity rows."""
    if not activity_log:
        return clean_html(
            """
            <div style="padding:1rem 0; color:#64748B; font-size:0.86rem; line-height:1.5;">
              No actions recorded yet in this session.<br/>
              Upload a resume or load a sample to begin tracking your workflow.
            </div>
            """
        )

    rows = []
    for item in activity_log[:4]:
        badge_cls = item.get("badge", "badge-blue")
        icon_txt = item.get("icon", "•")
        title = html.escape(item.get("title", "Session event"))
        rel_time = format_relative_time(item["timestamp"])
        rows.append(
            clean_html(
                f"""
                <div class="activity-row">
                  <div class="activity-left">
                    <span class="insight-badge {badge_cls}" style="width:24px; height:24px; font-size:0.72rem;">{html.escape(icon_txt)}</span>
                    <span class="activity-title" title="{title}">{title}</span>
                  </div>
                  <span class="activity-time">{rel_time}</span>
                </div>
                """
            )
        )
    return "".join(rows)


def render_actions_html(actions: List[str]) -> str:
    """Returns HTML for the Recommended Actions checklist."""
    rows = []
    for act in actions[:3]:
        rows.append(
            clean_html(
                f"""
                <div class="action-row">
                  <span class="action-check">✓</span>
                  <span>{act}</span>
                </div>
                """
            )
        )
    return "".join(rows)


def render_quick_workflow_html(has_resume: bool, has_jd: bool, has_analysis: bool) -> str:
    """Returns HTML for the 4-step Quick Workflow strip with live progress indicators."""
    n1 = "workflow-num workflow-num-done" if has_resume else "workflow-num"
    n2 = "workflow-num workflow-num-done" if has_jd else "workflow-num"
    n3 = "workflow-num workflow-num-done" if has_analysis else "workflow-num"
    n4 = "workflow-num workflow-num-done" if has_analysis else "workflow-num"

    t1 = "✓" if has_resume else "1"
    t2 = "✓" if has_jd else "2"
    t3 = "✓" if has_analysis else "3"
    t4 = "✓" if has_analysis else "4"

    return clean_html(
        f"""
        <div class="workflow-strip">
          <div class="workflow-title">Quick<br/>Workflow:</div>
          <div class="workflow-step">
            <div class="{n1}">{t1}</div>
            <div class="workflow-step-body">
              {_WF_ICON_UPLOAD}
              <div class="workflow-step-label">Upload Resume<br/><span style="color:#64748B; font-weight:500;">(PDF)</span></div>
            </div>
          </div>
          <div class="workflow-arrow">→</div>
          <div class="workflow-step">
            <div class="{n2}">{t2}</div>
            <div class="workflow-step-body">
              {_WF_ICON_JD}
              <div class="workflow-step-label">Add Job Description</div>
            </div>
          </div>
          <div class="workflow-arrow">→</div>
          <div class="workflow-step">
            <div class="{n3}">{t3}</div>
            <div class="workflow-step-body">
              {_WF_ICON_RUN}
              <div class="workflow-step-label">Run Analysis</div>
            </div>
          </div>
          <div class="workflow-arrow">→</div>
          <div class="workflow-step">
            <div class="{n4}">{t4}</div>
            <div class="workflow-step-body">
              {_WF_ICON_RES}
              <div class="workflow-step-label">Get Your Results</div>
            </div>
          </div>
        </div>
        """
    )


def render_test_results_table_html(test_results: List[Dict[str, Any]]) -> str:
    """Renders a responsive, truncation-free HTML table for the 7 automated test scenarios."""
    rows_html = []
    for r in test_results:
        res_code = r["Result"]
        if res_code == "PASS":
            badge_cls = "qa-badge qa-badge-pass"
        elif res_code == "FAIL":
            badge_cls = "qa-badge qa-badge-fail"
        else:
            badge_cls = "qa-badge qa-badge-check"

        rows_html.append(
            clean_html(
                f"""
                <tr>
                  <td data-label="Scenario"><b>{html.escape(str(r['Scenario']))}</b></td>
                  <td data-label="Input Pair">{html.escape(str(r['Input']))}</td>
                  <td data-label="Overall Score" class="qa-num">{html.escape(str(r['Overall Score']))}</td>
                  <td data-label="Skill Coverage" class="qa-num">{html.escape(str(r['Skill Coverage']))}</td>
                  <td data-label="Matched" class="qa-num">{html.escape(str(r['Matched Skills']))}</td>
                  <td data-label="Missing" class="qa-num">{html.escape(str(r['Missing Skills']))}</td>
                  <td data-label="Result"><span class="{badge_cls}">{html.escape(res_code)}</span></td>
                  <td data-label="Details">{html.escape(str(r['Details']))}</td>
                </tr>
                """
            )
        )

    return clean_html(
        f"""
        <div class="qa-table-wrap">
          <table class="qa-table">
            <thead>
              <tr>
                <th>Scenario</th>
                <th>Input Pair</th>
                <th>Overall</th>
                <th>Coverage</th>
                <th>Matched</th>
                <th>Missing</th>
                <th>Result</th>
                <th>Verification Details</th>
              </tr>
            </thead>
            <tbody>
              {''.join(rows_html)}
            </tbody>
          </table>
        </div>
        """
    )


def render_founder_profile_html(assets_dir: Path) -> str:
    """
    Renders the REXUMA AI Founder Profile card for the About page.
    Uses a real photo if assets/founder.(png|jpg|jpeg) is provided, otherwise a clean placeholder.
    """
    photo_html = None
    for ext in ("png", "jpg", "jpeg", "webp"):
        cand = assets_dir / f"founder.{ext}"
        if cand.exists():
            mime = "image/png" if ext == "png" else f"image/{'jpeg' if ext in ('jpg', 'jpeg') else ext}"
            b64 = base64.b64encode(cand.read_bytes()).decode("ascii")
            photo_html = (
                f'<img src="data:{mime};base64,{b64}" alt="Md Sharique Ahsan" '
                'style="width:100%;height:100%;object-fit:cover;display:block;"/>'
            )
            photo_caption = "Founder Portrait"
            break

    if photo_html is None:
        placeholder_svg = """
        <svg width="124" height="124" viewBox="0 0 124 124" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="62" cy="45" r="21" fill="#93C5FD" fill-opacity="0.9"/>
          <path d="M26 108C26 86 42 74 62 74C82 74 98 86 98 108" fill="#60A5FA" fill-opacity="0.88"/>
          <circle cx="96" cy="28" r="10" fill="#06B6D4" fill-opacity="0.28" stroke="#22D3EE" stroke-width="1.5"/>
          <text x="96" y="32" text-anchor="middle" fill="#E0F2FE" font-family="Arial, sans-serif" font-size="9" font-weight="700">AI</text>
        </svg>
        """
        photo_html = svg_to_img(placeholder_svg, alt="Founder Photograph Placeholder", style="width:100%;height:100%;display:block;")
        photo_caption = "Photo Placeholder"

    linkedin_icon = svg_to_img(
        '<svg width="15" height="15" viewBox="0 0 24 24" fill="#2563EB" xmlns="http://www.w3.org/2000/svg"><path d="M19 3A2 2 0 0 1 21 5V19A2 2 0 0 1 19 21H5A2 2 0 0 1 3 19V5A2 2 0 0 1 5 3H19M18.5 18.5V13.2A3.26 3.26 0 0 0 15.24 9.94C14.39 9.94 13.4 10.46 12.92 11.24V10.13H10.13V18.5H12.92V13.57C12.92 12.8 13.54 12.17 14.31 12.17A1.4 1.4 0 0 1 15.71 13.57V18.5H18.5M6.88 8.56A1.68 1.68 0 0 0 8.56 6.88C8.56 5.95 7.81 5.19 6.88 5.19A1.69 1.69 0 0 0 5.19 6.88C5.19 7.81 5.95 8.56 6.88 8.56M8.27 18.5V10.13H5.5V18.5H8.27Z"/></svg>',
        alt="LinkedIn",
        style="width:15px;height:15px;display:block;",
    )
    github_icon = svg_to_img(
        '<svg width="15" height="15" viewBox="0 0 24 24" fill="#0F172A" xmlns="http://www.w3.org/2000/svg"><path d="M12 2A10 10 0 0 0 2 12C2 16.42 4.87 20.17 8.84 21.5C9.34 21.58 9.5 21.27 9.5 21C9.5 20.77 9.5 20.14 9.5 19.31C6.73 19.91 6.14 17.97 6.14 17.97C5.68 16.81 5.03 16.5 5.03 16.5C4.12 15.88 5.1 15.9 5.1 15.9C6.1 15.97 6.63 16.93 6.63 16.93C7.5 18.45 8.97 18 9.54 17.76C9.63 17.11 9.89 16.67 10.17 16.42C7.95 16.17 5.62 15.31 5.62 11.5C5.62 10.39 6 9.5 6.65 8.79C6.55 8.54 6.2 7.5 6.75 6.15C6.75 6.15 7.59 5.88 9.5 7.17C10.29 6.95 11.15 6.84 12 6.84C12.85 6.84 13.71 6.95 14.5 7.17C16.41 5.88 17.25 6.15 17.25 6.15C17.8 7.5 17.45 8.54 17.35 8.79C18 9.5 18.38 10.39 18.38 11.5C18.38 15.32 16.04 16.16 13.81 16.41C14.17 16.72 14.5 17.33 14.5 18.26C14.5 19.6 14.5 20.68 14.5 21C14.5 21.27 14.66 21.59 15.17 21.5C19.14 20.16 22 16.42 22 12A10 10 0 0 0 12 2Z"/></svg>',
        alt="GitHub",
        style="width:15px;height:15px;display:block;",
    )

    return clean_html(
        f"""
        <div class="founder-card">
          <div class="founder-grid">
            <div class="founder-photo-col">
              <div class="founder-avatar-ring">
                <div class="founder-avatar-inner">{photo_html}</div>
              </div>
              <span class="founder-photo-note">{photo_caption}</span>
            </div>
            <div class="founder-info-col">
              <div class="founder-top-row">
                <div>
                  <div class="founder-name">Md Sharique Ahsan</div>
                  <div class="founder-role-pill">Founder of REXUMA AI</div>
                </div>
                <div class="founder-team-badge">⚡ Team NEXORYTH • REXUMA AI</div>
              </div>
              <div class="founder-bio-grid">
                <div class="founder-subbox">
                  <div class="founder-subbox-title">Introduction</div>
                  <p>
                    Md Sharique Ahsan is the Founder of <b>REXUMA AI</b> and leads the product initiative at
                    <b>NEXORYTH</b>, focused on building clear, reliable, and ethical resume intelligence tools.
                  </p>
                </div>
                <div class="founder-subbox">
                  <div class="founder-subbox-title" style="color:#7C3AED;">Founder Vision</div>
                  <p>
                    To replace opaque black-box resume screening with transparent, data-driven career insights—helping
                    candidates move honestly and confidently <i>from resume to opportunity</i>.
                  </p>
                </div>
              </div>
              <div class="founder-links-row">
                <div class="founder-social-group">
                  <span class="founder-social-pill" title="Placeholder until actual LinkedIn URL is provided">
                    {linkedin_icon} LinkedIn • <span style="color:#64748B;">URL Placeholder</span>
                  </span>
                  <span class="founder-social-pill" title="Placeholder until actual GitHub URL is provided">
                    {github_icon} GitHub • <span style="color:#64748B;">URL Placeholder</span>
                  </span>
                </div>
                <div class="founder-tagline-chip">REXUMA AI — “From Resume to Opportunity.”</div>
              </div>
            </div>
          </div>
        </div>
        """
    )
