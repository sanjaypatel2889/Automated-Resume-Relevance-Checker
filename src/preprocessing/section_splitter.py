"""Split resumes into named sections using heuristics."""
import re
from typing import Dict

DEFAULT_HEADINGS = ['experience', 'education', 'skills', 'projects', 'summary']

def split_sections(text: str) -> Dict[str, str]:
    text_lower = text.lower()
    sections = {}
    # Very naive splitter: look for headings
    for h in DEFAULT_HEADINGS:
        idx = text_lower.find(h)
        if idx != -1:
            sections[h] = text[idx: idx + 1000]  # placeholder
    if not sections:
        sections['full'] = text[:2000]
    return sections
