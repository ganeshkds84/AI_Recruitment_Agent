"""
Resume/CV parsing and extraction module.
"""

import re
from typing import Dict, List, Optional
from dataclasses import dataclass


@dataclass
class ResumeData:
    """Structured resume data."""
    name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: List[str] = None
    experience: List[Dict] = None
    education: List[Dict] = None
    summary: Optional[str] = None
    raw_text: Optional[str] = None
    
    def __post_init__(self):
        if self.skills is None:
            self.skills = []
        if self.experience is None:
            self.experience = []
        if self.education is None:
            self.education = []


class ResumeParser:
    """Parse resumes and extract structured information."""
    
    # Common skill keywords
    COMMON_SKILLS = [
        'python', 'java', 'javascript', 'react', 'node.js', 'sql', 'aws', 'docker',
        'kubernetes', 'git', 'machine learning', 'ai', 'data science', 'tensorflow',
        'pytorch', 'pandas', 'numpy', 'django', 'flask', 'fastapi', 'mongodb',
        'postgresql', 'redis', 'linux', 'agile', 'scrum', 'ci/cd', 'jenkins',
        'terraform', 'ansible', 'kubernetes', 'azure', 'gcp', 'rest api', 'graphql'
    ]
    
    def __init__(self):
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')
    
    def parse(self, resume_text: str) -> ResumeData:
        """
        Parse resume text and extract structured data.
        
        Args:
            resume_text: Raw resume text content
            
        Returns:
            ResumeData object with extracted information
        """
        resume_data = ResumeData(raw_text=resume_text)
        
        # Extract email
        emails = self.email_pattern.findall(resume_text)
        if emails:
            resume_data.email = emails[0]
        
        # Extract phone
        phones = self.phone_pattern.findall(resume_text)
        if phones:
            resume_data.phone = phones[0]
        
        # Extract name (usually first line or before email)
        resume_data.name = self._extract_name(resume_text)
        
        # Extract skills
        resume_data.skills = self._extract_skills(resume_text)
        
        # Extract experience
        resume_data.experience = self._extract_experience(resume_text)
        
        # Extract education
        resume_data.education = self._extract_education(resume_text)
        
        # Extract summary/objective
        resume_data.summary = self._extract_summary(resume_text)
        
        return resume_data
    
    def _extract_name(self, text: str) -> Optional[str]:
        """Extract candidate name from resume."""
        lines = text.split('\n')[:5]  # Check first 5 lines
        for line in lines:
            line = line.strip()
            if line and not any(char.isdigit() for char in line) and len(line.split()) <= 4:
                # Check if it doesn't look like a section header
                if line.lower() not in ['resume', 'cv', 'curriculum vitae', 'objective', 'summary']:
                    return line
        return None
    
    def _extract_skills(self, text: str) -> List[str]:
        """Extract skills from resume text."""
        text_lower = text.lower()
        found_skills = []
        
        # Look for skills section
        skills_section_patterns = [
            r'skills?\s*:?\s*(.*?)(?=\n\n|\n[A-Z]|$)',
            r'technical\s+skills?\s*:?\s*(.*?)(?=\n\n|\n[A-Z]|$)',
            r'competencies?\s*:?\s*(.*?)(?=\n\n|\n[A-Z]|$)',
        ]
        
        skills_text = ""
        for pattern in skills_section_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE | re.DOTALL)
            if match:
                skills_text = match.group(1)
                break
        
        # Extract skills from common list
        for skill in self.COMMON_SKILLS:
            if skill.lower() in text_lower:
                found_skills.append(skill.title())
        
        # Extract from skills section if found
        if skills_text:
            # Split by common delimiters
            skills_list = re.split(r'[,;•\-\n]', skills_text)
            for skill in skills_list:
                skill = skill.strip()
                if skill and len(skill) > 2:
                    found_skills.append(skill.title())
        
        # Remove duplicates and return
        return list(set(found_skills))
    
    def _extract_experience(self, text: str) -> List[Dict]:
        """Extract work experience from resume."""
        experience = []
        
        # Look for experience section
        exp_patterns = [
            r'experience\s*:?\s*(.*?)(?=\n\n(?:education|skills|projects)|$)',
            r'work\s+experience\s*:?\s*(.*?)(?=\n\n(?:education|skills|projects)|$)',
            r'employment\s*:?\s*(.*?)(?=\n\n(?:education|skills|projects)|$)',
        ]
        
        exp_text = ""
        for pattern in exp_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                exp_text = match.group(1)
                break
        
        if exp_text:
            # Split by job entries (look for dates or company names)
            entries = re.split(r'\n(?=\d{4}|\w+\s+\d{4}|[A-Z][a-z]+\s+[A-Z])', exp_text)
            for entry in entries[:5]:  # Limit to 5 most recent
                if entry.strip():
                    exp_entry = {
                        'title': self._extract_job_title(entry),
                        'company': self._extract_company(entry),
                        'duration': self._extract_duration(entry),
                        'description': entry[:500]  # First 500 chars
                    }
                    experience.append(exp_entry)
        
        return experience
    
    def _extract_education(self, text: str) -> List[Dict]:
        """Extract education information from resume."""
        education = []
        
        # Look for education section
        edu_patterns = [
            r'education\s*:?\s*(.*?)(?=\n\n(?:experience|skills|projects)|$)',
            r'academic\s+background\s*:?\s*(.*?)(?=\n\n(?:experience|skills|projects)|$)',
        ]
        
        edu_text = ""
        for pattern in edu_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                edu_text = match.group(1)
                break
        
        if edu_text:
            entries = re.split(r'\n(?=\d{4}|[A-Z][a-z]+)', edu_text)
            for entry in entries[:3]:  # Limit to 3 entries
                if entry.strip():
                    edu_entry = {
                        'degree': self._extract_degree(entry),
                        'institution': self._extract_institution(entry),
                        'year': self._extract_year(entry),
                    }
                    education.append(edu_entry)
        
        return education
    
    def _extract_summary(self, text: str) -> Optional[str]:
        """Extract summary or objective section."""
        summary_patterns = [
            r'summary\s*:?\s*(.*?)(?=\n\n(?:experience|education|skills)|$)',
            r'objective\s*:?\s*(.*?)(?=\n\n(?:experience|education|skills)|$)',
            r'profile\s*:?\s*(.*?)(?=\n\n(?:experience|education|skills)|$)',
        ]
        
        for pattern in summary_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                summary = match.group(1).strip()
                if len(summary) > 20:  # Valid summary
                    return summary[:500]  # Limit length
        return None
    
    def _extract_job_title(self, text: str) -> Optional[str]:
        """Extract job title from experience entry."""
        lines = text.split('\n')[:3]
        for line in lines:
            line = line.strip()
            if line and not re.search(r'\d{4}', line):  # Not a date line
                return line
        return None
    
    def _extract_company(self, text: str) -> Optional[str]:
        """Extract company name from experience entry."""
        lines = text.split('\n')[:5]
        for i, line in enumerate(lines):
            if i > 0 and line.strip():  # Usually after title
                return line.strip()
        return None
    
    def _extract_duration(self, text: str) -> Optional[str]:
        """Extract duration/date from experience entry."""
        date_pattern = r'(\d{4}|\w+\s+\d{4}).*?(\d{4}|\w+\s+\d{4}|present|current)'
        match = re.search(date_pattern, text, re.IGNORECASE)
        if match:
            return match.group(0)
        return None
    
    def _extract_degree(self, text: str) -> Optional[str]:
        """Extract degree from education entry."""
        degree_keywords = ['bachelor', 'master', 'phd', 'doctorate', 'diploma', 'certificate']
        for keyword in degree_keywords:
            if keyword in text.lower():
                # Extract the line containing the degree
                for line in text.split('\n'):
                    if keyword in line.lower():
                        return line.strip()
        return None
    
    def _extract_institution(self, text: str) -> Optional[str]:
        """Extract institution name from education entry."""
        lines = text.split('\n')
        for line in lines:
            line = line.strip()
            if line and not re.search(r'\d{4}', line):
                return line
        return None
    
    def _extract_year(self, text: str) -> Optional[str]:
        """Extract graduation year from education entry."""
        year_match = re.search(r'\b(19|20)\d{2}\b', text)
        if year_match:
            return year_match.group(0)
        return None

