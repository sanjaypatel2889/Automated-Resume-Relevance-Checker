import numpy as np
from typing import List, Dict
from rank_bm25 import BM25Okapi
import re
import math

# Correct imports from our new utils file
from .utils.utils import calculate_cosine_similarity

class Scorer:
    def __init__(self, hard_match_weight: float = 0.5, soft_match_weight: float = 0.5):
        """
        Initializes the Scorer with weights for hard and soft matching.
        """
        if not np.isclose(hard_match_weight + soft_match_weight, 1.0):
            print("Warning: Hard and soft match weights do not sum to 1.0. Normalizing...")
            total_weight = hard_match_weight + soft_match_weight
            self.hard_match_weight = hard_match_weight / total_weight
            self.soft_match_weight = soft_match_weight / total_weight
        else:
            self.hard_match_weight = hard_match_weight
            self.soft_match_weight = soft_match_weight

    def hard_match_score(self, resume: Dict, jd: Dict) -> Dict:
        """
        Calculates a hard match score based on keyword and skill overlap using BM25.
        """
        # We'll use a more refined list of skills from the JD for BM25.
        jd_skills = jd.get('must_have_skills', []) + jd.get('good_to_have_skills', [])
        resume_skills = resume.get('skills', [])

        if not jd_skills or not resume_skills:
            return {'score': 0.0, 'matched_skills': [], 'missing_skills': jd_skills}

        tokenized_jd = [re.findall(r'\w+', s.lower()) for s in jd_skills]
        tokenized_resume = [re.findall(r'\w+', s.lower()) for s in resume_skills]

        # Use BM25 for ranking
        bm25 = BM25Okapi(tokenized_resume)
        
        # Calculate BM25 score for each JD skill against the resume
        matched_scores = []
        matched_skills = []
        for i, jd_tokenized_skill in enumerate(tokenized_jd):
            doc_scores = bm25.get_scores(jd_tokenized_skill)
            max_score = np.max(doc_scores) if doc_scores.size > 0 else 0
            if max_score > 0:
                matched_scores.append(max_score)
                matched_skills.append(jd_skills[i])

        # A simple normalization for the final score
        score = sum(matched_scores) / len(jd_skills) if jd_skills else 0
        
        # Identify missing skills
        missing_skills = [s for s in jd_skills if s not in matched_skills]
        
        # A simple heuristic to provide a score even if BM25 score is very low
        if score > 0 and score < 0.1: score = 0.1

        return {
            'score': score,
            'matched_skills': matched_skills,
            'missing_skills': missing_skills
        }

    def semantic_match_score(self, resume_embedding: List[float], jd_embedding: List[float]) -> float:
        """
        Calculates a semantic match score based on cosine similarity of embeddings.
        """
        score = calculate_cosine_similarity(resume_embedding, jd_embedding)
        return score

    def get_final_score(self, hard_score: float, semantic_score: float) -> int:
        """
        Combines hard and semantic scores into a final weighted score (0-100).
        """
        final_score = (self.hard_match_weight * hard_score) + (self.soft_match_weight * semantic_score)
        return int(final_score * 100)