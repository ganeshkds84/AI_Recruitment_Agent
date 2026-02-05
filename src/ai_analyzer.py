"""
AI-powered analysis and insights for recruitment.
"""

from typing import List, Dict, Optional
from .resume_parser import ResumeData
from .job_matcher import JobPosting, MatchScore


class AIAnalyzer:
    """AI-powered analysis for recruitment insights."""
    
    def __init__(self):
        self.industry_keywords = {
            'software': ['software', 'developer', 'programming', 'coding', 'application'],
            'data': ['data', 'analytics', 'machine learning', 'ai', 'data science'],
            'finance': ['finance', 'banking', 'investment', 'trading', 'accounting'],
            'marketing': ['marketing', 'advertising', 'brand', 'campaign', 'social media'],
            'healthcare': ['healthcare', 'medical', 'hospital', 'patient', 'clinical'],
        }
    
    def analyze_resume(self, resume_data: ResumeData) -> Dict:
        """
        Analyze resume and provide AI-powered insights.
        
        Args:
            resume_data: Parsed resume data
            
        Returns:
            Dictionary with analysis results
        """
        analysis = {
            'completeness_score': self._calculate_completeness(resume_data),
            'strengths': self._identify_strengths(resume_data),
            'weaknesses': self._identify_weaknesses(resume_data),
            'industry_fit': self._identify_industry(resume_data),
            'experience_level': self._determine_experience_level(resume_data),
            'skill_diversity': self._calculate_skill_diversity(resume_data),
            'recommendations': self._generate_resume_recommendations(resume_data),
        }
        
        return analysis
    
    def generate_interview_questions(
        self, 
        resume_data: ResumeData, 
        job: JobPosting,
        match_score: MatchScore
    ) -> List[str]:
        """
        Generate AI-powered interview questions based on resume and job match.
        
        Args:
            resume_data: Parsed resume data
            job: Job posting
            match_score: Match score between candidate and job
            
        Returns:
            List of interview questions
        """
        questions = []
        
        # Questions about matched skills
        if match_score.matched_skills:
            questions.append(
                f"Can you tell us about your experience with {match_score.matched_skills[0]}? "
                f"Describe a project where you used it."
            )
        
        # Questions about missing skills
        if match_score.missing_skills:
            questions.append(
                f"How would you approach learning {match_score.missing_skills[0]} if hired?"
            )
        
        # Questions about experience
        if resume_data.experience:
            latest_exp = resume_data.experience[0]
            questions.append(
                f"Tell us about your role as {latest_exp.get('title', 'your previous position')} "
                f"at {latest_exp.get('company', 'your previous company')}."
            )
        
        # Questions about projects
        if resume_data.skills:
            questions.append(
                f"Describe a challenging project where you used {resume_data.skills[0] if resume_data.skills else 'your technical skills'}."
            )
        
        # Behavioral questions
        questions.extend([
            "What motivates you in your career?",
            "How do you handle tight deadlines and pressure?",
            "Describe a time when you had to learn a new technology quickly.",
            "What are your career goals for the next 5 years?",
        ])
        
        return questions[:10]  # Return top 10 questions
    
    def generate_candidate_summary(self, resume_data: ResumeData, match_score: MatchScore) -> str:
        """
        Generate AI-powered candidate summary.
        
        Args:
            resume_data: Parsed resume data
            match_score: Match score with job
            
        Returns:
            Summary text
        """
        summary_parts = []
        
        # Introduction
        name = resume_data.name or "The candidate"
        summary_parts.append(f"{name} presents a {'strong' if match_score.overall_score >= 75 else 'moderate' if match_score.overall_score >= 60 else 'developing'} profile for this position.")
        
        # Skills summary
        if match_score.matched_skills:
            summary_parts.append(
                f"Key strengths include expertise in {', '.join(match_score.matched_skills[:5])}."
            )
        
        # Experience summary
        if resume_data.experience:
            exp_count = len(resume_data.experience)
            summary_parts.append(
                f"Has {exp_count} {'position' if exp_count == 1 else 'positions'} of relevant experience."
            )
        
        # Education summary
        if resume_data.education:
            degree = resume_data.education[0].get('degree', 'education')
            summary_parts.append(f"Educational background includes {degree}.")
        
        # Match assessment
        if match_score.overall_score >= 80:
            summary_parts.append("Highly recommended for interview consideration.")
        elif match_score.overall_score >= 60:
            summary_parts.append("Worth considering with some skill development areas.")
        else:
            summary_parts.append("May require additional training or experience.")
        
        return " ".join(summary_parts)
    
    def _calculate_completeness(self, resume_data: ResumeData) -> float:
        """Calculate resume completeness score."""
        components = {
            'name': resume_data.name is not None,
            'email': resume_data.email is not None,
            'phone': resume_data.phone is not None,
            'skills': len(resume_data.skills) > 0,
            'experience': len(resume_data.experience) > 0,
            'education': len(resume_data.education) > 0,
            'summary': resume_data.summary is not None,
        }
        
        score = (sum(components.values()) / len(components)) * 100
        return round(score, 2)
    
    def _identify_strengths(self, resume_data: ResumeData) -> List[str]:
        """Identify candidate strengths."""
        strengths = []
        
        if len(resume_data.skills) >= 10:
            strengths.append("Diverse technical skill set")
        
        if len(resume_data.experience) >= 3:
            strengths.append("Extensive work experience")
        
        if resume_data.summary and len(resume_data.summary) > 100:
            strengths.append("Well-articulated professional summary")
        
        if resume_data.education:
            strengths.append("Strong educational background")
        
        if not strengths:
            strengths.append("Basic qualifications met")
        
        return strengths
    
    def _identify_weaknesses(self, resume_data: ResumeData) -> List[str]:
        """Identify candidate weaknesses."""
        weaknesses = []
        
        if len(resume_data.skills) < 5:
            weaknesses.append("Limited technical skills listed")
        
        if len(resume_data.experience) < 2:
            weaknesses.append("Limited work experience")
        
        if not resume_data.summary:
            weaknesses.append("Missing professional summary")
        
        if not resume_data.email:
            weaknesses.append("Missing contact information")
        
        if not weaknesses:
            weaknesses.append("No major weaknesses identified")
        
        return weaknesses
    
    def _identify_industry(self, resume_data: ResumeData) -> str:
        """Identify most likely industry fit."""
        text = (resume_data.summary or "") + " " + (resume_data.raw_text or "")
        text_lower = text.lower()
        
        industry_scores = {}
        for industry, keywords in self.industry_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            industry_scores[industry] = score
        
        if industry_scores:
            best_industry = max(industry_scores.items(), key=lambda x: x[1])
            if best_industry[1] > 0:
                return best_industry[0].title()
        
        return "General"
    
    def _determine_experience_level(self, resume_data: ResumeData) -> str:
        """Determine experience level."""
        exp_count = len(resume_data.experience)
        
        if exp_count >= 5:
            return "Senior"
        elif exp_count >= 3:
            return "Mid-level"
        elif exp_count >= 1:
            return "Junior"
        else:
            return "Entry-level"
    
    def _calculate_skill_diversity(self, resume_data: ResumeData) -> float:
        """Calculate skill diversity score."""
        if not resume_data.skills:
            return 0.0
        
        # Categorize skills
        categories = {
            'programming': ['python', 'java', 'javascript', 'c++', 'go', 'rust'],
            'web': ['react', 'vue', 'angular', 'html', 'css', 'node'],
            'data': ['sql', 'pandas', 'numpy', 'tensorflow', 'pytorch'],
            'cloud': ['aws', 'azure', 'gcp', 'docker', 'kubernetes'],
            'tools': ['git', 'jenkins', 'terraform', 'ansible'],
        }
        
        category_hits = set()
        for skill in resume_data.skills:
            skill_lower = skill.lower()
            for category, keywords in categories.items():
                if any(kw in skill_lower for kw in keywords):
                    category_hits.add(category)
                    break
        
        diversity = (len(category_hits) / len(categories)) * 100
        return round(diversity, 2)
    
    def _generate_resume_recommendations(self, resume_data: ResumeData) -> List[str]:
        """Generate recommendations for resume improvement."""
        recommendations = []
        
        if not resume_data.summary:
            recommendations.append("Add a professional summary or objective")
        
        if len(resume_data.skills) < 5:
            recommendations.append("Expand technical skills section")
        
        if not resume_data.email:
            recommendations.append("Include contact information")
        
        if len(resume_data.experience) < 2:
            recommendations.append("Highlight more work experience or projects")
        
        if not recommendations:
            recommendations.append("Resume is well-structured")
        
        return recommendations

