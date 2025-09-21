"""Extract keywords / skills from resume or JD text (simple heuristic)."""
import re
from typing import List

def extract_keywords(text: str, top_k: int = 30) -> List[str]:
    tokens = re.findall(r"[A-Za-z#+\-\.]{2,}", text)
    # naive frequency-based selection
    freq = {}
    for t in tokens:
        t_low = t.lower()
        freq[t_low] = freq.get(t_low, 0) + 1
    items = sorted(freq.items(), key=lambda x: -x[1])
    return [w for w,_ in items[:top_k]]
