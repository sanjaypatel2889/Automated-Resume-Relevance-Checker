import re
from typing import Dict, List, Optional
from .text_cleaner import clean_text

def parse_jd(jd_text: str) -> Optional[List[Dict]]:
    """
    Parses a single JD document which may contain multiple JDs.
    Returns a list of structured JD dictionaries.
    """
    cleaned_text = clean_text(jd_text)
    if not cleaned_text:
        return []

    # Use a regex to split the document into individual job descriptions
    jd_sections = re.split(r'(\d+\.\s*Data\s*Science\s*Interns|\d+\.\s*Data\s*Engineer\s*Intern)', cleaned_text, flags=re.IGNORECASE)

    parsed_jds = []
    
    # Process the sections
    if len(jd_sections) > 1:
        # The split gives us ['', '1. Data Science Interns', content, '2. Data Engineer Intern', content]
        for i in range(1, len(jd_sections), 2):
            role_title_raw = jd_sections[i]
            content = jd_sections[i+1]
            parsed_jds.append(parse_single_jd_section(role_title_raw, content))
    else:
        # Handle the case where there is only one JD in the document
        parsed_jds.append(parse_single_jd_section("Unspecified Role", cleaned_text))

    return parsed_jds

def parse_single_jd_section(role_title: str, section_text: str) -> Dict:
    """Parses a single section of JD text."""
    parsed_jd = {
        "title": role_title,
        "must_have_skills": [],
        "good_to_have_skills": [],
        "qualifications": "",
        "raw_text": section_text,
    }

    # Extract skills from various possible headers
    skills_regex = r'(?:skills:|requirements:|role overview:|job responsibilities:)(.*?)(?:eligibility|location|\Z)'
    skills_match = re.search(skills_regex, section_text, re.I | re.S)
    if skills_match:
        skills_raw = skills_match.group(1)
        # Find skills using common separators
        skills_list = re.split(r'[,\n-]', skills_raw)
        
        parsed_jd["must_have_skills"] = [skill.strip() for skill in skills_list if skill.strip()]

    # Extract qualifications
    qual_match = re.search(r'(?:qualification:|eligibility criteria:)(.*?)(?:job types|\Z)', section_text, re.I | re.S)
    if qual_match:
        parsed_jd["qualifications"] = qual_match.group(1).strip()
        
    return parsed_jd