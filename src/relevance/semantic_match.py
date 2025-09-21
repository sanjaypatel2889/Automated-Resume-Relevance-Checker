"""Semantic matching using embeddings."""
import numpy as np
from typing import List

def cosine_sim(a, b):
    a = np.array(a); b = np.array(b)
    if np.linalg.norm(a) == 0 or np.linalg.norm(b) == 0:
        return 0.0
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

def semantic_scores(jd_vec, resume_vecs: List[List[float]]):
    return [cosine_sim(jd_vec, rv) for rv in resume_vecs]
