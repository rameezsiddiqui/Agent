from __future__ import annotations
from typing import List
from dataclasses import dataclass

from research_agents import Finding, Source

@dataclass
class Section:
    title: str
    bullets: List[str]

class SynthesisAgent:
    def synthesize(self, question: str, findings: List[Finding], sources: List[Source]) -> List[Section]:
        buckets = {}
        for f in findings:
            buckets.setdefault(f.task, []).append(f)
        sections: List[Section] = []
        sections.append(Section(title="Executive Summary", bullets=[
            f"Question: {question}",
            f"Sources consulted: {len(sources)} (see References)",
            "See sections below for details and caveats."
        ]))
        for task, fs in buckets.items():
            bullets = []
            for f in fs[:6]:
                bullets.append(f"{f.claim[:180]} [^{f.source_idx+1}]")
            sections.append(Section(title=task, bullets=bullets))
        return sections