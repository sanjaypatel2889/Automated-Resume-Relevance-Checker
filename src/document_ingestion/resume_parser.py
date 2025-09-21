import re
from typing import Dict, List, Optional
from .text_cleaner import clean_text

def parse_resume(resume_text: str) -> Optional[Dict]:
    """
    Parses raw resume text into a structured dictionary with a more robust rule-based approach.
    """
    cleaned_resume_text = clean_text(resume_text)
    if not cleaned_resume_text:
        return None

    parsed_resume = {
        "name": "",
        "contact": "",
        "objective": "",
        "skills": [],
        "projects": [],
        "education": "",
        "certifications": [],
        "raw_text": cleaned_resume_text,
    }

    # Extract name from the first line
    lines = cleaned_resume_text.split('\n')
    if lines and len(lines[0].split()) < 5:
        parsed_resume["name"] = lines[0].strip().title()

    # Use a single regex to find all sections at once
    sections = re.split(r'^(objective|summary|skills|education|projects|certifications|experience|contact)\s*:\s*', cleaned_resume_text, flags=re.MULTILINE | re.IGNORECASE)
    
    # The split creates a list of [header, content, header, content, ...]
    if len(sections) > 1:
        for i in range(1, len(sections), 2):
            header = sections[i].lower()
            content = sections[i+1].strip()

            if header == "skills":
                parsed_resume["skills"] = [s.strip() for s in re.split(r'[,|•]', content) if s.strip()]
            elif header == "projects":
                parsed_resume["projects"] = [p.strip() for p in re.split(r'•', content) if p.strip()]
            elif header == "certifications":
                parsed_resume["certifications"] = [c.strip() for c in re.split(r'[-,|]', content) if c.strip()]
            elif header == "objective" or header == "summary":
                parsed_resume["objective"] = content
            elif header == "education":
                parsed_resume["education"] = content
            elif header == "experience":
                parsed_resume["experience"] = content
            elif header == "contact":
                parsed_resume["contact"] = content

    # As a fallback, try to extract skills from the whole text
    if not parsed_resume["skills"]:
        parsed_resume["skills"] = re.findall(r'\b(?:python|sql|tableau|pandas|numpy|r|spark|power bi)\b', cleaned_resume_text, re.I)

    return parsed_resume