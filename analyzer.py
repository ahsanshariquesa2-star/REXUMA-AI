"""
REXUMA AI - Resume Analysis & Job Matching Engine
Team: NEXORYTH
Tagline: From Resume to Opportunity.

Core NLP and Machine Learning module implementing TF-IDF vectorization,
Cosine Similarity, Skill Coverage, transparent scoring, and gap-driven recommendations.
"""

import re
from typing import Dict, List, Set, Any, Tuple, Optional
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from skill_extractor import (
    extract_skills_from_text,
    extract_education,
    extract_certifications,
    extract_experience_summary,
    analyze_resume_profile
)


def preprocess_text(text: str) -> str:
    """
    Normalizes text for NLP processing:
    - Lowercases text
    - Strips non-standard characters while keeping alphanumeric tokens and key skill punctuation
    - Collapses multiple whitespace
    """
    if not text:
        return ""
    # Standardize common variants
    normalized = text.lower()
    normalized = re.sub(r'[\r\n\t]+', ' ', normalized)
    normalized = re.sub(r'[^a-z0-9+#.\s-]', ' ', normalized)
    normalized = re.sub(r'\s+', ' ', normalized)
    return normalized.strip()


def analyze_job_description(jd_text: str) -> Dict[str, Any]:
    """
    Analyzes job description to extract required skills, education, experience, and keywords.
    """
    skills_data = extract_skills_from_text(jd_text)
    education = extract_education(jd_text)
    experience = extract_experience_summary(jd_text)

    # Heuristic for distinguishing "Required" vs "Preferred" skills
    req_skills: Set[str] = set()
    pref_skills: Set[str] = set()

    # Split JD into sections if identifiable
    lines = jd_text.splitlines()
    current_section = "general"

    for line in lines:
        lower_line = line.lower()
        if any(w in lower_line for w in ["preferred", "nice to have", "plus", "bonus", "desired", "good to have"]):
            current_section = "preferred"
        elif any(w in lower_line for w in ["required", "must have", "minimum qualifications", "requirements", "core competencies"]):
            current_section = "required"

        line_skills = extract_skills_from_text(line)["all_skills"]
        for s in line_skills:
            if current_section == "preferred":
                pref_skills.add(s)
            else:
                req_skills.add(s)

    # If all landed in required, maintain standard set
    all_jd_skills = skills_data["all_skills"]
    if not req_skills:
        req_skills = set(all_jd_skills)

    return {
        "all_skills": all_jd_skills,
        "technical_skills": skills_data["technical_skills"],
        "soft_skills": skills_data["soft_skills"],
        "skills_by_category": skills_data["skills_by_category"],
        "required_skills": sorted(list(req_skills)),
        "preferred_skills": sorted(list(pref_skills - req_skills)),
        "education_requirements": education,
        "experience_requirements": experience,
        "total_skills_count": len(all_jd_skills)
    }


def compute_tf_idf_similarity(text1: str, text2: str) -> float:
    """
    Computes Cosine Similarity between two text documents using Scikit-Learn TF-IDF.
    Returns float between 0.0 and 1.0.
    """
    clean1 = preprocess_text(text1)
    clean2 = preprocess_text(text2)

    if not clean1 or not clean2:
        return 0.0

    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 2),
        max_features=5000,
        sublinear_tf=True
    )

    try:
        tfidf_matrix = vectorizer.fit_transform([clean1, clean2])
        sim = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
        return float(np.clip(sim, 0.0, 1.0))
    except Exception:
        return 0.0


def generate_recommendations(
    matched_skills: List[str],
    missing_skills: List[str],
    resume_skills: List[str],
    skill_coverage: Optional[float],
    text_similarity: float
) -> List[Dict[str, str]]:
    """
    Generates actionable, honest, gap-specific recommendations for improving the resume.
    Ensures ethical framing (never tell candidates to fake qualifications).
    """
    recommendations = []

    # Missing critical skills
    if missing_skills:
        top_missing = missing_skills[:5]
        recommendations.append({
            "category": "Skill Alignment",
            "priority": "High",
            "title": f"Address Missing Core Skills ({len(missing_skills)} Identified)",
            "description": (
                f"The job description specifically requests competencies in: {', '.join(top_missing)}. "
                "If you possess hands-on experience or academic exposure to any of these tools, ensure they are "
                "prominently listed in your Skills section and referenced in your bullet points."
            )
        })

        recommendations.append({
            "category": "Project Impact",
            "priority": "High",
            "title": "Showcase Evidence-Based Projects",
            "description": (
                f"Demonstrate applied competency in {top_missing[0] if top_missing else 'key technologies'} "
                "by documenting a relevant portfolio or open-source project. Describe the problem, your architecture, "
                "and measurable outcomes (e.g., performance gains, user impact) rather than merely listing keywords."
            )
        })

    # Low text similarity despite some matched skills
    if text_similarity < 35.0:
        recommendations.append({
            "category": "Action Verb & Contextual Phrasing",
            "priority": "Medium",
            "title": "Incorporate Industry Context & Domain Terminology",
            "description": (
                "Your resume's vocabulary has moderate contextual overlap with the role description. "
                "Refine your bullet points using strong action verbs (e.g., 'Architected', 'Implemented', 'Engineered', 'Optimized') "
                "and mirror standard terminology from the target industry."
            )
        })

    # High coverage, fine-tuning advice
    if skill_coverage is not None and skill_coverage >= 70.0:
        recommendations.append({
            "category": "Leadership & Metrics",
            "priority": "Medium",
            "title": "Quantify Results in Experience Bullets",
            "description": (
                "You have strong technical alignment with this role. To stand out among top applicants, "
                "quantify your achievements using metrics (e.g., 'reduced API latency by 35%', 'managed pipeline for 100k daily events')."
            )
        })

    # Additional skills positioning
    if len(resume_skills) > len(matched_skills) + 5:
        recommendations.append({
            "category": "Resume Conciseness",
            "priority": "Low",
            "title": "Tailor Secondary Skills for Relevance",
            "description": (
                "You possess several valuable skills that were not explicitly requested by this job description. "
                "Keep them organized under categorized subheadings so they reinforce your versatility without distracting from core job requirements."
            )
        })

    # General ethical guideline
    recommendations.append({
        "category": "Professional Ethics",
        "priority": "Essential",
        "title": "Ethical Alignment Guideline",
        "description": (
            "Never fabricate or exaggerate skills, tools, or employment dates. "
            "Highlight genuine proficiencies and treat identified missing skills as a learning roadmap for skill growth."
        )
    })

    return recommendations


def match_resume_to_job(resume_text: str, jd_text: str) -> Dict[str, Any]:
    """
    Main matching engine function comparing resume text against job description.

    Educational scoring formula:
    - Skill Coverage Score = (Matched Required Skills / Total Required Skills) * 100
    - Text Similarity Score = Cosine Similarity(TF-IDF(Resume), TF-IDF(JD)) * 100
    - Overall Compatibility Score = (0.70 * Skill Coverage) + (0.30 * Text Similarity)

    Handles edge cases: empty text, no extracted skills, scanned PDFs.
    """
    # Profile & JD Analysis
    profile = analyze_resume_profile(resume_text)
    jd_analysis = analyze_job_description(jd_text)

    resume_skills_set = set(profile["skills"]["all_skills"])
    jd_skills_set = set(jd_analysis["all_skills"])

    matched_skills = sorted(list(resume_skills_set.intersection(jd_skills_set)))
    missing_skills = sorted(list(jd_skills_set - resume_skills_set))
    additional_skills = sorted(list(resume_skills_set - jd_skills_set))

    # Calculate TF-IDF Cosine Similarity
    raw_similarity = compute_tf_idf_similarity(resume_text, jd_text)
    text_similarity_score = round(raw_similarity * 100, 2)

    total_jd_skills = len(jd_skills_set)
    has_jd_skills = total_jd_skills > 0

    if has_jd_skills:
        skill_coverage_score = round((len(matched_skills) / total_jd_skills) * 100, 2)
        overall_match_score = round((0.70 * skill_coverage_score) + (0.30 * text_similarity_score), 2)
        score_explanation = (
            f"Compatibility is calculated using 70% Skill Coverage ({skill_coverage_score:.1f}%) "
            f"and 30% Text Similarity ({text_similarity_score:.1f}%)."
        )
    else:
        # Edge case: No skills detected in JD
        skill_coverage_score = None
        overall_match_score = text_similarity_score
        score_explanation = (
            "No recognized technical skills were identified in the provided job description. "
            f"Overall score reflects pure TF-IDF textual similarity ({text_similarity_score:.1f}%)."
        )

    # Clamping
    overall_match_score = float(np.clip(overall_match_score, 0.0, 100.0))

    # Recommendations
    recommendations = generate_recommendations(
        matched_skills=matched_skills,
        missing_skills=missing_skills,
        resume_skills=profile["skills"]["all_skills"],
        skill_coverage=skill_coverage_score,
        text_similarity=text_similarity_score
    )

    return {
        "overall_match_score": overall_match_score,
        "skill_coverage_score": skill_coverage_score,
        "text_similarity_score": text_similarity_score,
        "has_jd_skills": has_jd_skills,
        "score_explanation": score_explanation,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "additional_skills": additional_skills,
        "total_required_skills": total_jd_skills,
        "matched_skills_count": len(matched_skills),
        "missing_skills_count": len(missing_skills),
        "candidate_profile": profile,
        "jd_analysis": jd_analysis,
        "recommendations": recommendations,
        "methodology": {
            "model_type": "TF-IDF N-Gram Vectorizer + Rule-Based Skill Extraction + Cosine Similarity",
            "skill_weight": 0.70,
            "text_weight": 0.30,
            "notice": (
                "REXUMA AI educational matching algorithm. Not an official ATS score or hiring guarantee."
            )
        }
    }
