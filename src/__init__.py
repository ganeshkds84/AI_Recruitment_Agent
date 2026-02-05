"""
AI-Powered Recruitment Agent - A comprehensive recruitment solution.
"""

__version__ = "2.0.0"

# Resume parsing
from .resume_parser import ResumeParser, ResumeData

# Job matching
from .job_matcher import JobMatcher, JobPosting, MatchScore

# AI Analysis
from .ai_analyzer import AIAnalyzer

__all__ = [
    # Resume parsing
    "ResumeParser",
    "ResumeData",
    # Job matching
    "JobMatcher",
    "JobPosting",
    "MatchScore",
    # AI Analysis
    "AIAnalyzer",
]
