"""
Resume-based interview question generator.
NO external imports required.
"""


def generate_questions(text: str) -> list:
    questions = []
    t = text.lower()

    # ── Technical / Language ──────────────────────────────────
    if "python" in t:
        questions.append("Explain your experience with Python. What projects have you built with it?")
    if "java" in t and "javascript" not in t:
        questions.append("Describe your experience with Java and any frameworks you've used.")
    if "javascript" in t or "js" in t:
        questions.append("How have you used JavaScript in your projects? Any frameworks like React or Node?")
    if "c++" in t or "cpp" in t:
        questions.append("Can you walk us through a challenging C++ project you've worked on?")
    if "sql" in t or "database" in t or "mysql" in t or "postgresql" in t:
        questions.append("How do you approach database design and query optimization?")

    # ── AI / ML / Data ───────────────────────────────────────
    if "machine learning" in t or "ml" in t:
        questions.append("Describe a machine learning model you built end-to-end — from data to deployment.")
    if "deep learning" in t or "neural" in t or "tensorflow" in t or "pytorch" in t:
        questions.append("Walk me through your experience with deep learning architectures.")
    if "data" in t and ("analysis" in t or "analytics" in t or "science" in t):
        questions.append("How do you handle data preprocessing, missing values, and feature engineering?")
    if "nlp" in t or "natural language" in t:
        questions.append("Explain a Natural Language Processing task you've worked on.")

    # ── Cloud / DevOps ────────────────────────────────────────
    if "aws" in t or "amazon web" in t:
        questions.append("Which AWS services have you used, and how did you architect your solution?")
    if "azure" in t:
        questions.append("Describe your experience with Microsoft Azure and any managed services you've used.")
    if "docker" in t or "kubernetes" in t or "k8s" in t:
        questions.append("How have you used containerization in your projects?")
    if "ci/cd" in t or "devops" in t or "jenkins" in t or "github actions" in t:
        questions.append("Describe your CI/CD pipeline setup and deployment workflow.")

    # ── Web / API ─────────────────────────────────────────────
    if "rest" in t or "api" in t:
        questions.append("How do you design and document RESTful APIs?")
    if "react" in t or "angular" in t or "vue" in t:
        questions.append("Explain your frontend development experience and how you manage state.")

    # ── Soft skills / Generic ─────────────────────────────────
    if "team" in t or "collaboration" in t or "agile" in t or "scrum" in t:
        questions.append("Tell me about a time you worked in a team under tight deadlines.")
    if "project" in t or "led" in t or "managed" in t:
        questions.append("Describe a project you led. What was your role and what was the outcome?")

    # ── Always-included HR questions ──────────────────────────
    questions += [
        "Tell me about yourself and what makes you a strong candidate for this role.",
        "What is your greatest professional strength, and how have you applied it?",
        "Describe a challenging problem you solved and walk us through your approach.",
        "Where do you see yourself in the next 3–5 years?",
        "Why should we hire you over other candidates?",
    ]

    # Remove duplicates while preserving order
    seen = set()
    unique = []
    for q in questions:
        if q not in seen:
            seen.add(q)
            unique.append(q)

    return unique[:10]   # cap at 10 questions