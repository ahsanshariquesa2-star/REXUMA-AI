"""
REXUMA AI - Skill & Profile Extraction Module
Team: NEXORYTH
Tagline: From Resume to Opportunity.

Extracts candidate contact details, technical skills, professional/soft skills,
education qualifications, certifications, and experience indicators.
"""

import re
from typing import Dict, List, Set, Any, Optional

# Comprehensive ontology of Technical Skills categorized by domain
TECHNICAL_SKILLS_ONTOLOGY: Dict[str, List[str]] = {
    "Programming Languages": [
        "Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "C", "Go", "Golang",
        "Rust", "Ruby", "PHP", "Swift", "Kotlin", "Scala", "Dart", "R", "MATLAB",
        "SQL", "HTML5", "HTML", "CSS3", "CSS", "Bash", "Shell", "PowerShell", "Perl"
    ],
    "Web & Backend Frameworks": [
        "React", "React.js", "Next.js", "Vue.js", "Vue", "Nuxt.js", "Angular",
        "Node.js", "Express.js", "Express", "Django", "Flask", "FastAPI", "Spring Boot",
        "Spring", "ASP.NET", ".NET Core", ".NET", "Ruby on Rails", "Rails", "Laravel",
        "GraphQL", "REST API", "RESTful API", "WebSockets", "gRPC", "Tailwind CSS",
        "Bootstrap", "Material UI", "Redux", "Zustand"
    ],
    "AI, ML & Data Science": [
        "Machine Learning", "Deep Learning", "Artificial Intelligence", "NLP",
        "Natural Language Processing", "Computer Vision", "Large Language Models", "LLMs",
        "Generative AI", "Transformers", "Scikit-learn", "TensorFlow", "PyTorch", "Keras",
        "Pandas", "NumPy", "OpenCV", "Hugging Face", "NLTK", "Spacy", "TF-IDF",
        "Data Analysis", "Data Visualization", "Matplotlib", "Seaborn", "Tableau",
        "Power BI", "BigQuery", "Apache Spark", "Spark", "Hadoop", "Feature Engineering"
    ],
    "Cloud & DevOps": [
        "AWS", "Amazon Web Services", "Microsoft Azure", "Azure", "Google Cloud Platform",
        "GCP", "Google Cloud", "Docker", "Kubernetes", "CI/CD", "Continuous Integration",
        "Continuous Deployment", "Jenkins", "GitHub Actions", "GitLab CI", "Terraform",
        "Ansible", "Linux", "Unix", "Nginx", "Apache", "Serverless", "Prometheus",
        "Grafana", "CloudFormation", "Helm"
    ],
    "Databases & Storage": [
        "PostgreSQL", "Postgres", "MySQL", "MongoDB", "Redis", "SQLite",
        "Microsoft SQL Server", "Oracle Database", "Oracle", "Cassandra", "DynamoDB",
        "Elasticsearch", "Neo4j", "Firebase", "Supabase", "Snowflake"
    ],
    "Software Engineering & Tools": [
        "Git", "GitHub", "GitLab", "Bitbucket", "Jira", "Confluence", "Agile", "Scrum",
        "Kanban", "Object-Oriented Programming", "OOP", "Data Structures", "Algorithms",
        "System Design", "Microservices", "Design Patterns", "Unit Testing", "Test Driven Development",
        "TDD", "Integration Testing", "Postman", "Swagger", "Docker Compose"
    ]
}

# Professional & Soft Skills
SOFT_SKILLS_LIST: List[str] = [
    "Communication", "Written Communication", "Verbal Communication",
    "Leadership", "Team Leadership", "Problem Solving", "Critical Thinking",
    "Team Collaboration", "Teamwork", "Time Management", "Adaptability",
    "Agile Methodology", "Project Management", "Analytical Thinking",
    "Presentation Skills", "Decision Making", "Negotiation", "Conflict Resolution",
    "Attention to Detail", "Cross-Functional Collaboration", "Mentorship",
    "Client Management", "Strategic Planning", "Emotional Intelligence"
]

# Educational Degree Patterns
DEGREE_PATTERNS = [
    (r"\b(Ph\.?D\.?|Doctor of Philosophy|Doctorate)\b", "Doctorate / Ph.D."),
    (r"\b(Master of Technology|M\.?Tech\.?)\b", "M.Tech"),
    (r"\b(Master of Science|M\.?S\.?|M\.?Sc\.?)\b", "M.S. / M.Sc"),
    (r"\b(Master of Computer Applications|M\.?C\.?A\.?)\b", "MCA"),
    (r"\b(Master of Business Administration|M\.?B\.?A\.?)\b", "MBA"),
    (r"\b(Master['’]?s\s+(?:Degree|in)?)\b", "Master's Degree"),
    (r"\b(Bachelor of Technology|B\.?Tech\.?)\b", "B.Tech"),
    (r"\b(Bachelor of Engineering|B\.?E\.?)\b", "B.E."),
    (r"\b(Bachelor of Science|B\.?S\.?|B\.?Sc\.?)\b", "B.S. / B.Sc"),
    (r"\b(Bachelor of Computer Applications|B\.?C\.?A\.?)\b", "BCA"),
    (r"\b(Bachelor['’]?s\s+(?:Degree|in)?)\b", "Bachelor's Degree"),
    (r"\b(Associate['’]?s\s+(?:Degree|in)?)\b", "Associate Degree"),
    (r"\b(Diploma in [A-Za-z\s]+|High School Diploma)\b", "Diploma"),
]

# Major / Fields of Study
FIELD_PATTERNS = [
    r"Computer Science and Engineering",
    r"Computer Science",
    r"Information Technology",
    r"Software Engineering",
    r"Artificial Intelligence",
    r"Data Science",
    r"Machine Learning",
    r"Cybersecurity",
    r"Electrical Engineering",
    r"Electronics and Communication",
    r"Mechanical Engineering",
    r"Information Systems",
    r"Business Administration",
    r"Mathematics",
    r"Statistics"
]

# Known Certification keywords
CERTIFICATION_KEYWORDS = [
    r"AWS Certified (?:Solutions Architect|Developer|SysOps|Cloud Practitioner|DevOps Engineer)[a-zA-Z\s]*",
    r"AWS Certified[a-zA-Z\s]*",
    r"Microsoft Certified:? (?:Azure Fundamentals|Azure Developer|Azure Solutions Architect|DevOps Engineer)[a-zA-Z\s]*",
    r"Azure Certified[a-zA-Z\s]*",
    r"Google Cloud Certified (?:Associate|Professional)[a-zA-Z\s]*",
    r"Google (?:Data Analytics|Cloud|IT Support) Professional Certificate",
    r"Certified Kubernetes (?:Administrator|Application Developer|CKA|CKAD)",
    r"CKA|CKAD",
    r"Project Management Professional|PMP",
    r"Certified Scrum Master|CSM|Professional Scrum Master|PSM\s?I+",
    r"CompTIA (?:Security\+|Network\+|A\+|CySA\+|Cloud\+)",
    r"Cisco Certified Network Associate|CCNA",
    r"Certified Information Systems Security Professional|CISSP",
    r"TensorFlow Developer Certificate",
    r"DeepLearning\.AI (?:Specialization|Certificate)",
    r"Meta (?:Front-End|Back-End) Developer Professional Certificate",
    r"Oracle Certified (?:Associate|Professional)",
    r"HashiCorp Certified:? Terraform Associate"
]


def extract_email(text: str) -> Optional[str]:
    """Extract candidate email using standard RFC-compliant pattern."""
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    matches = re.findall(pattern, text)
    if matches:
        # Return first valid match
        return matches[0].strip().rstrip('.')
    return None


def extract_phone(text: str) -> Optional[str]:
    """Extract candidate phone number across common international and domestic formats."""
    # Matches +1-234-567-8901, +91 9876543210, (123) 456-7890, 123-456-7890, etc.
    patterns = [
        r'(?:\+\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}',
        r'\+\d{1,3}\s?\d{10}',
        r'\b\d{10}\b'
    ]
    for pattern in patterns:
        matches = re.findall(pattern, text)
        if matches:
            cleaned = matches[0].strip()
            # Basic sanity check (ensure it has at least 7 digits)
            if sum(c.isdigit() for c in cleaned) >= 7:
                return cleaned
    return None


def extract_candidate_name(text: str, email: Optional[str] = None) -> Optional[str]:
    """
    Attempt to extract candidate name from the top header lines of a resume.
    Avoids headings like 'Curriculum Vitae', 'Resume', contact words, etc.
    """
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return None

    # Noise titles to ignore
    ignored_keywords = {
        "resume", "curriculum vitae", "cv", "profile", "contact", "summary",
        "portfolio", "github", "linkedin", "phone", "email", "education",
        "experience", "skills", "objective", "address", "page"
    }

    # Inspect top 6 lines
    for line in lines[:6]:
        # Skip if contains email or phone
        if "@" in line or re.search(r'\d{3}', line) or "http" in line.lower() or "www." in line.lower():
            continue

        # Clean line
        cleaned = re.sub(r'[^a-zA-Z\s.]', '', line).strip()
        words = cleaned.split()

        # Name is typically 2 to 4 words, each word capitalized, length 4 to 35 chars
        if 2 <= len(words) <= 4:
            lower_line = cleaned.lower()
            if any(ign in lower_line for ign in ignored_keywords):
                continue
            # Check capitalization
            if all(w[0].isupper() for w in words if len(w) > 0):
                if 4 <= len(cleaned) <= 35:
                    return cleaned

    # Fallback: if email is present, check username part for a name
    if email:
        username = email.split('@')[0]
        parts = re.split(r'[._-]', username)
        if len(parts) == 2 and all(p.isalpha() and len(p) >= 2 for p in parts):
            return f"{parts[0].capitalize()} {parts[1].capitalize()}"

    return None


def _find_keyword_in_text(keyword: str, text: str) -> bool:
    """
    Check if a skill keyword exists in text with proper word boundary isolation.
    Handles special characters like C++, C#, .NET, Node.js, Next.js safely.
    """
    # Special character cases
    if keyword.lower() in ["c++", "c#", ".net", "c"]:
        if keyword.lower() == "c++":
            pattern = r'(?:\b|(?<=\s))c\+\+(?:(?=\s)|[\s,;.!)]|$)'
            return bool(re.search(pattern, text, re.IGNORECASE))
        elif keyword.lower() == "c#":
            pattern = r'(?:\b|(?<=\s))c\#(?:(?=\s)|[\s,;.!)]|$)'
            return bool(re.search(pattern, text, re.IGNORECASE))
        elif keyword.lower() == ".net":
            pattern = r'(?:\b|(?<=\s))\.net(?:(?=\s)|[\s,;.!)]|$)'
            return bool(re.search(pattern, text, re.IGNORECASE))
        elif keyword.lower() == "c":
            # Avoid single letter C false positives: look for " C " or "C language" or "C/C++"
            pattern = r'(?:\bC\b(?:\s+programming|\s+language)?|C/C\+\+)'
            return bool(re.search(pattern, text))
    elif keyword.lower() in ["r"]:
        # R programming language
        pattern = r'(?:\bR\b\s+(?:programming|language|script)|(?<=[,\s])R(?=[,\s]))'
        return bool(re.search(pattern, text))
    elif keyword.lower() in ["go"]:
        # Go or Golang
        pattern = r'(?:\bGolang\b|\bGo\s+programming|\bGo\s+language\b)'
        return bool(re.search(pattern, text, re.IGNORECASE))

    # General escape for regex
    escaped = re.escape(keyword)
    # Ensure boundary unless it ends/starts with non-word char
    pattern = rf'(?<!\w){escaped}(?!\w)'
    return bool(re.search(pattern, text, re.IGNORECASE))


def extract_skills_from_text(text: str) -> Dict[str, Any]:
    """
    Extracts all recognized technical and soft skills from raw text.
    Returns:
        dict:
            "technical_skills": list of all unique technical skills found
            "skills_by_category": dict mapping category to list of found skills
            "soft_skills": list of soft/professional skills found
            "all_skills": unified set of all identified skills
    """
    extracted_tech: Set[str] = set()
    category_map: Dict[str, List[str]] = {}

    for category, skill_list in TECHNICAL_SKILLS_ONTOLOGY.items():
        found_in_cat = []
        for skill in skill_list:
            if _find_keyword_in_text(skill, text):
                # Standardize variant names (e.g., React.js -> React)
                canonical = skill
                found_in_cat.append(canonical)
                extracted_tech.add(canonical)
        if found_in_cat:
            category_map[category] = sorted(list(set(found_in_cat)))

    extracted_soft: List[str] = []
    for soft_skill in SOFT_SKILLS_LIST:
        if _find_keyword_in_text(soft_skill, text):
            extracted_soft.append(soft_skill)

    all_skills = sorted(list(extracted_tech.union(set(extracted_soft))))

    return {
        "technical_skills": sorted(list(extracted_tech)),
        "skills_by_category": category_map,
        "soft_skills": sorted(list(set(extracted_soft))),
        "all_skills": all_skills,
        "total_skills_count": len(all_skills)
    }


def extract_education(text: str) -> List[Dict[str, str]]:
    """
    Detect degrees, certifications, and academic fields mentioned in the text.
    """
    detected_education = []

    # Detect degrees
    for pattern, degree_name in DEGREE_PATTERNS:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            # Check context around degree (±80 characters) to capture field or year
            start = max(0, match.start() - 30)
            end = min(len(text), match.end() + 100)
            context = text[start:end].replace('\n', ' ')

            # Look for field of study
            detected_field = None
            for field in FIELD_PATTERNS:
                if re.search(rf"\b{field}\b", context, re.IGNORECASE):
                    detected_field = field
                    break

            # Look for graduation year (1990 - 2030)
            year_match = re.search(r'\b(19\d{2}|20[0-3]\d)\b', context)
            year = year_match.group(0) if year_match else None

            detected_education.append({
                "degree": degree_name,
                "field": detected_field or "General / Unspecified",
                "year": year or "Not specified",
                "raw_match": match.group(0)
            })

    # Deduplicate by degree and field
    unique_education = []
    seen = set()
    for item in detected_education:
        key = (item["degree"], item["field"])
        if key not in seen:
            seen.add(key)
            unique_education.append(item)

    return unique_education


def extract_certifications(text: str) -> List[str]:
    """Extract recognized professional certifications."""
    certs = []
    for cert_regex in CERTIFICATION_KEYWORDS:
        matches = re.findall(cert_regex, text, re.IGNORECASE)
        for m in matches:
            clean_cert = m.strip()
            if clean_cert and clean_cert not in certs:
                certs.append(clean_cert)
    return certs


def extract_experience_summary(text: str) -> Dict[str, Any]:
    """
    Extract indicators of work experience (years mentioned, project count, role titles).
    """
    years_patterns = [
        r'(\d+(?:\.\d+)?)\+?\s*(?:years?|yrs?)(?:\s+of)?\s+experience',
        r'experience\s*(?:of|:)?\s*(\d+(?:\.\d+)?)\+?\s*(?:years?|yrs?)'
    ]
    detected_years = None
    for pattern in years_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            try:
                detected_years = float(match.group(1))
                break
            except ValueError:
                pass

    # Look for projects section
    project_indicators = len(re.findall(r'\b(?:Project|Projects|Key Projects)\b', text, re.IGNORECASE))
    has_projects_section = bool(re.search(r'\b(?:Projects|Personal Projects|Key Projects|Academic Projects)\b', text, re.IGNORECASE))

    # Look for common role titles
    common_roles = [
        "Software Engineer", "Frontend Developer", "Backend Developer",
        "Full Stack Developer", "Data Scientist", "Machine Learning Engineer",
        "DevOps Engineer", "Cloud Architect", "Product Manager", "System Administrator",
        "Intern", "Data Analyst", "Solutions Architect", "UI/UX Designer"
    ]
    found_roles = [role for role in common_roles if re.search(rf'\b{re.escape(role)}\b', text, re.IGNORECASE)]

    return {
        "estimated_years": detected_years,
        "has_projects_section": has_projects_section,
        "identified_roles": found_roles
    }


def analyze_resume_profile(resume_text: str) -> Dict[str, Any]:
    """
    Complete profile extraction pipeline from resume text.
    """
    email = extract_email(resume_text)
    phone = extract_phone(resume_text)
    name = extract_candidate_name(resume_text, email)
    skills_data = extract_skills_from_text(resume_text)
    education = extract_education(resume_text)
    certifications = extract_certifications(resume_text)
    experience = extract_experience_summary(resume_text)

    return {
        "candidate_name": name or "Candidate Profile",
        "email": email or "Not detected",
        "phone": phone or "Not detected",
        "skills": skills_data,
        "education": education,
        "certifications": certifications,
        "experience": experience,
        "raw_text": resume_text
    }
