import numpy as np
from typing import List

def calculate_cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """
    Calculates the cosine similarity between two vectors.
    """
    vec1_np = np.array(vec1)
    vec2_np = np.array(vec2)
    
    dot_product = np.dot(vec1_np, vec2_np)
    magnitude_vec1 = np.linalg.norm(vec1_np)
    magnitude_vec2 = np.linalg.norm(vec2_np)
    
    if magnitude_vec1 == 0 or magnitude_vec2 == 0:
        return 0.0
    
    return dot_product / (magnitude_vec1 * magnitude_vec2)

# Placeholder for a list of common soft skills
soft_skill_list = [
    "communication", "teamwork", "problem-solving", "leadership",
    "adaptability", "time management", "creativity", "collaboration",
    "critical thinking", "emotional intelligence", "flexibility", "patience"
]