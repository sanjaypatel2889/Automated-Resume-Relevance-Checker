"""Keyword and fuzzy matchers."""
import difflib

def keyword_score(jd_keywords, resume_keywords):
    common = set(jd_keywords).intersection(set(resume_keywords))
    return len(common) / (len(jd_keywords) + 1e-9)
