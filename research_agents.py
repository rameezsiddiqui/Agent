# shortened content for brevity
from __future__ import annotations
import os, requests
from dataclasses import dataclass
from typing import List, Dict, Optional
from bs4 import BeautifulSoup

@dataclass
class Source:
    title: str
    url: str
    snippet: str
    rating: str

@dataclass
class Finding:
    task: str
    claim: str
    quote: str
    source_idx: int

# Implementations of TavilyProvider, DuckDuckGoProvider, FactFinderAgent, SourceCheckerAgent, ConflictDetector go here
