"""Generate actionable feedback given relevance scores (LLM-friendly prompts)."""
def generate_feedback(jd_title: str, relevance_score: float, top_gaps: list):
    prompt = f"Resume relevance for job '{jd_title}' is {relevance_score:.2f}. Gaps: {top_gaps}. Provide concise tips to improve the resume."
    # This function should call an LLM for nice text; here we return a placeholder.
    return {
        'prompt': prompt,
        'advice': 'Highlight experience relevant to required skills, add specific metrics, and reorder skills to match JD.'
    }
