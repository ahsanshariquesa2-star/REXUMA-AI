# REXUMA AI ⚡
### Intelligent Resume Analysis & Job Matching Platform
**Development Team:** NEXORYTH  
**Product Tagline:** *"From Resume to Opportunity."*  
**Category:** AI Resume Intelligence & Candidate-Role Alignment

---

## 🌐 Live Demo

**REXUMA AI – From Resume to Opportunity**

🚀 **Try the live application:**

https://rexuma-ai-qcsh2odddpwgqcwuktnjoz.streamlit.app

Developed by **NEXORYTH**.

---

## 1. Executive Summary & Product Vision

**REXUMA AI** is a modern, high-performance web application engineered to bridge the information gap between job seekers and competitive opportunities. Designed specifically for students, fresh graduates, career switchers, and seasoned professionals, REXUMA AI analyzes text-based PDF resumes, extracts multidimensional profile information, benchmarks skills against job descriptions, and calculates transparent, data-driven compatibility metrics.

Unlike conventional Applicant Tracking Systems (ATS) that operate as opaque black boxes, REXUMA AI provides complete transparency into its dual-component NLP matching algorithm, offers actionable recommendations to address skill gaps, and exports publication-ready analysis reports in plain-text and PDF formats.

---

## 2. Problem Statement & Core Objectives

### The Problem
- **The Black Box Dilemma:** Modern job applicants frequently submit resumes into corporate ATS portals without understanding why their profiles are rejected or deprioritized.
- **Skill Invisibility:** Candidates often possess critical competencies but fail to phrase or highlight them in formats recognizable by search and ranking algorithms.
- **Unethical "ATS Hack" Myths:** Unverified online advice encourages candidates to engage in "white fonting" or fabricating credentials, which damages professional credibility.

### Key Objectives
1. **Accurate PDF Extraction:** Ingest text-based PDF resumes reliably without cloud service fees or external API keys.
2. **Deterministic & Semantic Matching:** Combine exact domain skill coverage with Scikit-learn TF-IDF n-gram vectorization and cosine similarity.
3. **Actionable Gap Discovery:** Explicitly distinguish between *Matched Skills*, *Missing Skills (Gaps)*, and *Additional Strengths*.
4. **Honest, Ethical Recommendations:** Deliver guidance focused on verifiable projects, measurable accomplishments, and realistic learning pathways.
5. **Portability:** Allow users to download analysis reports instantly in formatted TXT or PDF formats.

---

## 3. Technology Stack

REXUMA AI is built entirely with locally executable, open-source technologies:

| Domain | Technology / Library | Purpose |
| :--- | :--- | :--- |
| **Framework** | [Streamlit](https://streamlit.io/) (>=1.30.0) | Interactive reactive UI, state management, and dashboard |
| **NLP & AI/ML** | [Scikit-learn](https://scikit-learn.org/) (>=1.3.0) | TF-IDF n-gram vectorization, sublinear TF scaling, Cosine Similarity |
| **PDF Processing** | [PDFPlumber](https://github.com/jsvine/pdfplumber) (>=0.10.0) | Structure-aware layout extraction and page parsing |
| **Data Processing** | [Pandas](https://pandas.pydata.org/) (>=2.0.0) & Python Stdlib | Data normalization, tabular evaluation, and test matrices |
| **Data Visualization** | [Matplotlib](https://matplotlib.org/) (>=3.8.0) | Dark-themed donut charts, horizontal bar charts, and score gauges |
| **PDF Report Generation** | [ReportLab](https://www.reportlab.com/) (>=4.0.0) | High-fidelity downloadable PDF analysis report generator |
| **Styling & Theme** | Custom CSS3 + HTML5 | Linear/Vercel-inspired charcoal & dark navy SaaS theme |

---

## 4. System Architecture

```
                    ┌─────────────────────────┐
                    │   User Input Interface  │
                    │   (PDF Upload / JD Text)│
                    └────────────┬────────────┘
                                 │
                 ┌───────────────┴───────────────┐
                 ▼                               ▼
    ┌─────────────────────────┐     ┌─────────────────────────┐
    │      pdf_extractor      │     │  analyze_job_description│
    │   (PDFPlumber Parser)   │     │   (Section & Skill NLP) │
    └────────────┬────────────┘     └────────────┬────────────┘
                 ▼                               ▼
    ┌─────────────────────────┐     ┌─────────────────────────┐
    │     skill_extractor     │     │      JD Skill Set       │
    │ (Ontology + Regex Match)│     │  (Required / Preferred) │
    └────────────┬────────────┘     └────────────┬────────────┘
                 │                               │
                 └───────────────┬───────────────┘
                                 ▼
                    ┌─────────────────────────┐
                    │       analyzer.py       │
                    │   Dual-Engine Scorer:   │
                    │  1. Skill Coverage (70%)│
                    │  2. TF-IDF Cosine (30%) │
                    └────────────┬────────────┘
                                 │
         ┌───────────────────────┼───────────────────────┐
         ▼                       ▼                       ▼
┌──────────────────┐    ┌──────────────────┐    ┌──────────────────┐
│Results Dashboard │    │  Matplotlib Data │    │ report_generator │
│ (Cards & Badges) │    │  Visualizations  │    │  (TXT & PDF)     │
└──────────────────┘    └──────────────────┘    └──────────────────┘
```

---

## 5. Algorithmic Matching Engine & Scoring Formula

REXUMA AI evaluates candidates through a transparent, dual-perspective scoring methodology:

### 1. Skill Coverage Score (Weight: 70%)
Measures the proportion of explicit technical competencies and domain proficiencies demanded by the job description that are demonstrably present in the candidate's resume:

$$\text{Skill Coverage Score} = \left( \frac{\text{Matched Required Skills}}{\text{Total Identified Required Skills in Job}} \right) \times 100$$

*Why 70%?* In technical recruitment, core stack proficiencies (e.g., Python, Kubernetes, PostgreSQL, React) represent mandatory qualification thresholds.

### 2. Text Cosine Similarity Score (Weight: 30%)
Calculates the semantic and vocabulary overlap between the entire resume document and the job description using Scikit-Learn `TfidfVectorizer` (unigrams and bigrams, sublinear term frequency) and Cosine Similarity:

$$\text{Cosine Similarity} = \frac{\vec{v}_{\text{resume}} \cdot \vec{v}_{\text{job}}}{\|\vec{v}_{\text{resume}}\| \|\vec{v}_{\text{job}}\|}$$
$$\text{Text Similarity Score} = \text{Cosine Similarity} \times 100$$

*Why 30%?* TF-IDF captures contextual nuance, senior-level phrasing, architectural paradigms (e.g., Microservices, High Availability, Agile), and domain-specific terminology that may not be captured by isolated keywords.

### 3. Overall Compatibility Score
$$\text{Overall Compatibility Score} = (0.70 \times \text{Skill Coverage Score}) + (0.30 \times \text{Text Similarity Score})$$

### Edge Case Guardrails
- **Zero Identified JD Skills:** If a non-technical or generic job description is supplied, REXUMA AI safely falls back to pure TF-IDF cosine similarity, displaying an explicit disclosure to prevent division by zero.
- **Scanned Image-Only PDFs:** Detected via character density thresholds (< 25 alphanumeric characters). Displays a helpful advisory explaining that OCR is outside the MVP scope.

> **Educational Disclaimer:** REXUMA AI is an educational career intelligence tool developed by NEXORYTH. The compatibility score is an algorithmic heuristic for resume-job alignment; it does not claim to represent official ATS systems, predict hiring decisions, or guarantee interviews.

---

## 6. Project Directory Structure

```
REXUMA-AI/
│
├── app.py                     # Main Streamlit web application & multi-page navigation
├── analyzer.py                # Matching engine, TF-IDF cosine similarity & scoring logic
├── pdf_extractor.py           # PDFPlumber extraction, page parsing & scanned detection
├── skill_extractor.py         # Ontology-based skill recognition & candidate info extraction
├── report_generator.py        # Publication-ready TXT and PDF report generation
├── create_samples_and_test.py # Test suite exercising all 7 scenarios & sample PDF generator
├── requirements.txt           # Verified Python package dependencies
├── README.md                  # Comprehensive technical documentation
├── .gitignore                 # Standard clean Git ignores
│
├── assets/
│   ├── style.css              # Custom dark SaaS theme (Linear/Vercel aesthetic)
│   └── logo.png               # High-resolution brand logo & emblem
│
└── samples/                   # Pre-generated realistic test resumes
    ├── sample_senior_fullstack.pdf
    ├── sample_ai_ml_engineer.pdf
    ├── sample_junior_web_dev.pdf
    └── sample_scanned_dummy.pdf
```

---

## 7. Installation & Setup Instructions

### Prerequisites
- Python 3.10+
- Terminal (PowerShell, Command Prompt, Bash, or Zsh)

### Local Setup
Clone or navigate to the project directory and run:

```bash
# 1. Navigate to project folder
cd REXUMA-AI

# 2. Create isolated Python virtual environment
python -m venv .venv

# 3. Activate the virtual environment
# On Windows PowerShell:
.venv\Scripts\activate
# (If execution policies restrict scripts, run: Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass)
# On macOS / Linux:
# source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Launch the REXUMA AI application
streamlit run app.py
```

The application will start locally and open in your default browser at:
`http://localhost:8501`

### Streamlit Community Cloud Deployment
- **Main file path:** `app.py`
- **Dependencies file:** `requirements.txt`

---

## 8. Verification & Test Suite

REXUMA AI includes a dedicated automated test suite verifying all 7 mandatory testing scenarios:

```powershell
# Run the automated test suite and sample generator
python create_samples_and_test.py
```

### Test Scenarios Summary:
1. **High Match Resume:** Full-Stack developer matched against Full-Stack role (Score: ~78%, Skill Coverage: 100%, 0 gaps).
2. **Moderate Match Resume:** AI/ML specialist matched against Full-Stack role (Score: ~25%, Partial skill overlap).
3. **Low Match Resume:** Junior developer matched against Senior ML role (Score: 0%, 0 required skills found).
4. **Invalid PDF Handling:** Corrupted or non-PDF binary payload cleanly caught with friendly error message.
5. **Empty Job Description:** Input safeguard cleanly caught without runtime crashes.
6. **Scanned PDF (No Extractable Text):** Zero-text detection activates `is_scanned=True` with clear OCR limitation advisory.
7. **Job Description With No Identifiable Skills:** Handled safely without divide-by-zero errors; falls back to text similarity.

Users can also run these tests live inside the web UI under the **"🧪 Test Scenarios Suite"** navigation tab.

---

## 9. Limitations (MVP Scope)

- **Optical Character Recognition (OCR):** Scanned, flattened image PDFs are detected and rejected with a polite message. OCR processing (e.g. Tesseract) is planned for future releases.
- **English Language Optimization:** Skill dictionaries and regex patterns are optimized for English-language resumes and technical roles.
- **Single Job Matching:** The MVP compares one resume against one target job description per session.

---

## 10. Future Development Roadmap (Layer 2)

- [ ] **Semantic Embedding Matching:** Integration of local sentence transformers (e.g., `all-MiniLM-L6-v2`) for latent semantic alignment.
- [ ] **OCR Engine Integration:** Local Tesseract OCR pipeline for scanned and photographed resumes.
- [ ] **Multi-Job Comparison Matrix:** Batch comparison of a single resume across multiple candidate job openings.
- [ ] **ATS Formatting Diagnostics:** Heuristic layout checker detecting tables, columns, or graphics that confuse traditional ATS parsers.
- [ ] **Interactive AI Career Coach:** Step-by-step interactive prompt assistant to craft bullet points following the Google "XYZ" formula (*Accomplished [X], as measured by [Y], by doing [Z]*).

---

## 11. Brand & Attribution

- **Product Name:** REXUMA AI
- **Tagline:** *"From Resume to Opportunity."*
- **Development Team:** **NEXORYTH**
- **License:** MIT Open Source License
