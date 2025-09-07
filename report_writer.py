from __future__ import annotations
from typing import List
from dataclasses import dataclass

from research_agents import Source
from synthesis_agent import Section

@dataclass
class Report:
    markdown: str

class ReportWriter:
    def build(self, question: str, sections: List[Section], sources: List[Source], conflicts: List[str]) -> Report:
        lines: List[str] = []
        lines.append(f"# Deep Research Report\n")
        lines.append(f"**Question:** {question}\n\n")
        for sec in sections:
            lines.append(f"## {sec.title}\n")
            for b in sec.bullets:
                lines.append(f"- {b}")
            lines.append("")
        if conflicts:
            lines.append("## Conflicts & Disagreements\n")
            for c in conflicts:
                lines.append(f"- {c}")
            lines.append("")
        lines.append("## References\n")
        for i, s in enumerate(sources, start=1):
            lines.append(f"[{i}] {s.title} — {s.url} ({s.rating})")
        md = "\n".join(lines).strip() + "\n"
        return Report(markdown=md)