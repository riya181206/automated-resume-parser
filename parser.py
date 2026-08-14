import re
import pdfplumber
import spacy
from docx import Document


nlp = spacy.load("en_core_web_sm")


# Skills our parser can recognize
SKILLS = [
    "Python",
    "Java",
    "C",
    "C++",
    "JavaScript",
    "HTML",
    "CSS",
    "SQL",
    "Flask",
    "Django",
    "React",
    "Node.js",
    "Machine Learning",
    "Deep Learning",
    "Artificial Intelligence",
    "Data Science",
    "TensorFlow",
    "PyTorch",
    "Git",
    "GitHub",
    "Docker",
    "MongoDB",
    "MySQL",
    "PostgreSQL",
    "NLP",
    "OpenCV"
]


def extract_text_from_pdf(file_path):
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text


def extract_text_from_docx(file_path):
    document = Document(file_path)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def extract_text(file_path):

    if file_path.lower().endswith(".pdf"):
        return extract_text_from_pdf(file_path)

    elif file_path.lower().endswith(".docx"):
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Only PDF and DOCX files are supported.")


def extract_email(text):

    pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b'

    match = re.search(pattern, text)

    return match.group(0) if match else "Not found"


def extract_phone(text):

    pattern = r'(?<!\d)(?:\+91[-\s]?)?[6-9]\d{9}(?!\d)'

    match = re.search(pattern, text)

    return match.group(0) if match else "Not found"


def extract_name(text):

    doc = nlp(text)

    for entity in doc.ents:

        if entity.label_ == "PERSON":
            return entity.text

    return "Not found"


def extract_skills(text):

    found_skills = []

    text_lower = text.lower()

    for skill in SKILLS:

        if skill.lower() in text_lower:
            found_skills.append(skill)

    return found_skills


def extract_education(text):

    education_keywords = [
        "B.Tech",
        "B.E",
        "Bachelor",
        "M.Tech",
        "M.E",
        "Master",
        "BCA",
        "MCA",
        "B.Sc",
        "M.Sc",
        "MBA",
        "PhD",
        "Computer Science",
        "Information Technology"
    ]

    found_education = []

    text_lower = text.lower()

    for keyword in education_keywords:

        if keyword.lower() in text_lower:
            found_education.append(keyword)

    return found_education


def parse_resume(file_path):

    text = extract_text(file_path)

    data = {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "skills": extract_skills(text),

        "education": extract_education(text),

        "raw_text": text
    }

    return data