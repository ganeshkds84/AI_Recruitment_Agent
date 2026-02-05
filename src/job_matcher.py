"""
AI-Powered job matching and candidate ranking system.
"""

from typing import List, Dict, Tuple
from dataclasses import dataclass
import re
from .resume_parser import ResumeData


@dataclass
class JobPosting:
    """Job posting data structure."""
    title: str
    description: str
    required_skills: List[str]
    preferred_skills: List[str]
    experience_years: int
    location: str = ""
    company: str = ""
    
    def __post_init__(self):
        if self.required_skills is None:
            self.required_skills = []
        if self.preferred_skills is None:
            self.preferred_skills = []


@dataclass
class MatchScore:
    """Candidate-job match score."""
    candidate_name: str
    job_title: str
    overall_score: float
    skills_match: float
    experience_match: float
    education_match: float
    summary_match: float
    matched_skills: List[str]
    missing_skills: List[str]
    recommendations: List[str]


class JobMatcher:
    """AI-powered job matching system."""
    
    def __init__(self):
        self.skill_synonyms = {
            'python': ['python', 'py', 'django', 'flask', 'fastapi'],
            'javascript': ['javascript', 'js', 'node.js', 'nodejs', 'react', 'vue', 'angular'],
            'java': ['java', 'spring', 'hibernate'],
            'sql': ['sql', 'mysql', 'postgresql', 'database'],
            'aws': ['aws', 'amazon web services', 'ec2', 's3'],
            'machine learning': ['ml', 'machine learning', 'deep learning', 'ai', 'artificial intelligence'],
        }
    
    def match_candidate(self, resume_data: ResumeData, job: JobPosting) -> MatchScore:
        """
        Match a candidate to a job posting and calculate match score.
        
        Args:
            resume_data: Parsed resume data
            job: Job posting details
            
        Returns:
            MatchScore with detailed matching information
        """
        # Calculate skill match
        skills_score, matched_skills, missing_skills = self._calculate_skills_match(
            resume_data.skills, job.required_skills, job.preferred_skills
        )
        
        # Calculate experience match
        experience_score = self._calculate_experience_match(
            resume_data.experience, job.experience_years
        )
        
        # Calculate education match
        education_score = self._calculate_education_match(resume_data.education)
        
        # Calculate summary/description match
        summary_score = self._calculate_text_match(
            resume_data.summary or resume_data.raw_text or "",
            job.description
        )
        
        # Calculate overall score (weighted average)
        overall_score = (
            skills_score * 0.40 +
            experience_score * 0.30 +
            education_score * 0.15 +
            summary_score * 0.15
        )
        
        # Generate recommendations
        recommendations = self._generate_recommendations(
            matched_skills, missing_skills, experience_score, skills_score
        )
        
        return MatchScore(
            candidate_name=resume_data.name or "Unknown",
            job_title=job.title,
            overall_score=round(overall_score, 2),
            skills_match=round(skills_score, 2),
            experience_match=round(experience_score, 2),
            education_match=round(education_score, 2),
            summary_match=round(summary_score, 2),
            matched_skills=matched_skills,
            missing_skills=missing_skills,
            recommendations=recommendations
        )
    
    def rank_candidates(self, candidates: List[ResumeData], job: JobPosting) -> List[Tuple[ResumeData, MatchScore]]:
        """
        Rank multiple candidates for a job posting.
        
        Args:
            candidates: List of parsed resume data
            job: Job posting details
            
        Returns:
            List of tuples (candidate, match_score) sorted by score (highest first)
        """
        matches = []
        for candidate in candidates:
            match_score = self.match_candidate(candidate, job)
            matches.append((candidate, match_score))
        
        # Sort by overall score (descending)
        matches.sort(key=lambda x: x[1].overall_score, reverse=True)
        return matches
    
    def _calculate_skills_match(
        self, 
        candidate_skills: List[str], 
        required_skills: List[str],
        preferred_skills: List[str]
    ) -> Tuple[float, List[str], List[str]]:
        """Calculate skills matching score."""
        candidate_skills_lower = [s.lower() for s in candidate_skills]
        required_skills_lower = [s.lower() for s in required_skills]
        preferred_skills_lower = [s.lower() for s in preferred_skills]
        
        matched_skills = []
        missing_skills = []
        
        # Check required skills
        required_matched = 0
        for req_skill in required_skills_lower:
            if self._skill_match(req_skill, candidate_skills_lower):
                matched_skills.append(req_skill.title())
                required_matched += 1
            else:
                missing_skills.append(req_skill.title())
        
        # Check preferred skills
        preferred_matched = 0
        for pref_skill in preferred_skills_lower:
            if self._skill_match(pref_skill, candidate_skills_lower):
                if pref_skill.title() not in matched_skills:
                    matched_skills.append(pref_skill.title())
                preferred_matched += 1
        
        # Calculate score
        if not required_skills:
            # If no required skills, base score on preferred skills
            if preferred_skills:
                score = (preferred_matched / len(preferred_skills)) * 100
            else:
                score = 50  # Neutral score if no skills specified
        else:
            # Weight: 70% required, 30% preferred
            required_score = (required_matched / len(required_skills)) * 70
            preferred_score = 0
            if preferred_skills:
                preferred_score = (preferred_matched / len(preferred_skills)) * 30
            score = required_score + preferred_score
        
        return min(score, 100), matched_skills, missing_skills
    
    def _skill_match(self, skill: str, candidate_skills: List[str]) -> bool:
        """Check if a skill matches any candidate skill (including synonyms)."""
        skill_lower = skill.lower()
        
        # Direct match
        if skill_lower in candidate_skills:
            return True
        
        # Check synonyms
        for key, synonyms in self.skill_synonyms.items():
            if skill_lower in synonyms:
                for synonym in synonyms:
                    if synonym in candidate_skills:
                        return True
        
        # Partial match
        for candidate_skill in candidate_skills:
            if skill_lower in candidate_skill or candidate_skill in skill_lower:
                return True
        
        return False
    
    def _calculate_experience_match(self, experience: List[Dict], required_years: int) -> float:
        """Calculate experience match score."""
        if not experience:
            return 0.0
        
        # Estimate years of experience from number of positions
        estimated_years = len(experience) * 1.5  # Rough estimate
        
        if estimated_years >= required_years:
            return 100.0
        elif required_years == 0:
            return 100.0
        else:
            # Linear scaling
            return min((estimated_years / required_years) * 100, 100.0)
    
    def _calculate_education_match(self, education: List[Dict]) -> float:
        """Calculate education match score."""
        if not education:
            return 50.0  # Neutral if no education info
        
        # Higher score for more education entries
        score = min(len(education) * 30, 100)
        
        # Bonus for advanced degrees
        for edu in education:
            degree = edu.get('degree', '').lower()
            if any(word in degree for word in ['master', 'phd', 'doctorate']):
                score = min(score + 20, 100)
                break
        
        return score
    
    def _calculate_text_match(self, candidate_text: str, job_text: str) -> float:
        """Calculate text similarity match using keyword overlap."""
        if not candidate_text or not job_text:
            return 50.0
        
        # Extract keywords (simple approach)
        candidate_words = set(re.findall(r'\b\w{4,}\b', candidate_text.lower()))
        job_words = set(re.findall(r'\b\w{4,}\b', job_text.lower()))
        
        if not job_words:
            return 50.0
        
        # Calculate overlap
        overlap = len(candidate_words & job_words)
        total_unique = len(job_words)
        
        if total_unique == 0:
            return 50.0
        
        # Score based on keyword overlap
        score = (overlap / total_unique) * 100
        return min(score, 100.0)
    
    def _generate_recommendations(
        self,
        matched_skills: List[str],
        missing_skills: List[str],
        experience_score: float,
        skills_score: float
    ) -> List[str]:
        """Generate recommendations for candidate improvement."""
        recommendations = []
        
        if skills_score < 70:
            if missing_skills:
                recommendations.append(
                    f"Consider learning: {', '.join(missing_skills[:3])}"
                )
        
        if experience_score < 70:
            recommendations.append(
                "Gain more relevant work experience in the field"
            )
        
        if skills_score >= 80 and experience_score >= 80:
            recommendations.append("Strong candidate - ready for interview")
        
        if not recommendations:
            recommendations.append("Good overall match with the job requirements")
        
        return recommendations

