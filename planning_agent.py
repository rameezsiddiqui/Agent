from __future__ import annotations
from typing import List

class PlanningAgent:
    def plan(self, question: str) -> List[str]:
        q = question.strip().lower()
        if any(k in q for k in ["compare", "vs", "versus"]):
            parts = [p.strip(" .?") for p in q.replace("versus", "vs").split("vs")]
            base = q.split("compare")[-1].strip(" .?") if "compare" in q else q
            subqs = [f"Research background, strengths, weaknesses for: {p}" for p in parts if p]
            subqs.append(f"Find high-quality comparison studies about: {base}")
            return [s for s in subqs if s]
        return [
            f"Define key terms and scope for: {question}",
            f"Identify major themes, subtopics, and stakeholders for: {question}",
            f"Gather statistics, timelines, and credible expert views for: {question}",
            f"Collect critiques, risks, and open controversies for: {question}",
        ]