"""
AI-Powered Recruitment Agent - Streamlit Interface
"""

import streamlit as st
import tempfile
import os
from pathlib import Path
from typing import List
import io

# PDF and DOCX parsing imports
try:
    import PyPDF2
    PDF_AVAILABLE = True
except ImportError:
    PDF_AVAILABLE = False

try:
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    DOCX_AVAILABLE = False

from src import (
    ResumeParser,
    ResumeData,
    JobMatcher,
    JobPosting,
    MatchScore,
    AIAnalyzer,
)

# Page configuration
st.set_page_config(
    page_title="AI-Powered Recruitment Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #2c3e50;
        margin-top: 2rem;
        margin-bottom: 1rem;
        border-bottom: 2px solid #3498db;
        padding-bottom: 0.5rem;
    }
    .match-score {
        font-size: 2rem;
        font-weight: bold;
        text-align: center;
        padding: 1rem;
        border-radius: 0.5rem;
    }
    .score-high {
        background-color: #d4edda;
        color: #155724;
    }
    .score-medium {
        background-color: #fff3cd;
        color: #856404;
    }
    .score-low {
        background-color: #f8d7da;
        color: #721c24;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'resumes' not in st.session_state:
    st.session_state.resumes = []
if 'jobs' not in st.session_state:
    st.session_state.jobs = []

# Initialize parsers
@st.cache_resource
def get_parser():
    return ResumeParser()

@st.cache_resource
def get_matcher():
    return JobMatcher()

@st.cache_resource
def get_analyzer():
    return AIAnalyzer()

parser = get_parser()
matcher = get_matcher()
analyzer = get_analyzer()

# Helper functions for file parsing
def extract_text_from_pdf(file_bytes):
    """Extract text from PDF file."""
    try:
        pdf_file = io.BytesIO(file_bytes)
        pdf_reader = PyPDF2.PdfReader(pdf_file)
        text = ""
        for page in pdf_reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        st.error(f"Error reading PDF: {str(e)}")
        return None

def extract_text_from_docx(file_bytes):
    """Extract text from DOCX file."""
    try:
        docx_file = io.BytesIO(file_bytes)
        doc = Document(docx_file)
        text = "\n".join([paragraph.text for paragraph in doc.paragraphs])
        return text
    except Exception as e:
        st.error(f"Error reading DOCX: {str(e)}")
        return None

# Helper functions for displaying data
def display_resume_data(resume_data: ResumeData):
    """Display parsed resume data."""
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("👤 Contact Information")
        st.write(f"**Name:** {resume_data.name or 'N/A'}")
        st.write(f"**Email:** {resume_data.email or 'N/A'}")
        st.write(f"**Phone:** {resume_data.phone or 'N/A'}")
    
    with col2:
        st.subheader("💼 Experience")
        if resume_data.experience:
            for exp in resume_data.experience[:3]:
                st.write(f"**{exp.get('title', 'N/A')}** at {exp.get('company', 'N/A')}")
        else:
            st.write("No experience found")
    
    st.subheader("🛠️ Skills")
    if resume_data.skills:
        st.write(", ".join(resume_data.skills))
    else:
        st.write("No skills found")
    
    if resume_data.education:
        st.subheader("🎓 Education")
        for edu in resume_data.education:
            st.write(f"**{edu.get('degree', 'N/A')}** - {edu.get('institution', 'N/A')}")
    
    if resume_data.summary:
        st.subheader("📝 Summary")
        st.write(resume_data.summary)

def display_job_posting(job: JobPosting):
    """Display job posting details."""
    st.subheader("Job Details")
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Title:** {job.title}")
        st.write(f"**Company:** {job.company or 'N/A'}")
        st.write(f"**Location:** {job.location or 'N/A'}")
        st.write(f"**Experience Required:** {job.experience_years} years")
    
    with col2:
        st.write("**Required Skills:**")
        st.write(", ".join(job.required_skills))
        
        if job.preferred_skills:
            st.write("**Preferred Skills:**")
            st.write(", ".join(job.preferred_skills))
    
    st.write("**Description:**")
    st.write(job.description)

def display_match_results(candidate: ResumeData, match_score: MatchScore, job: JobPosting):
    """Display match results."""
    # Overall score
    score_class = "score-high" if match_score.overall_score >= 75 else "score-medium" if match_score.overall_score >= 60 else "score-low"
    st.markdown(f'<div class="match-score {score_class}">Match Score: {match_score.overall_score}%</div>', unsafe_allow_html=True)
    
    # Detailed scores
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Skills Match", f"{match_score.skills_match}%")
    with col2:
        st.metric("Experience Match", f"{match_score.experience_match}%")
    with col3:
        st.metric("Education Match", f"{match_score.education_match}%")
    with col4:
        st.metric("Summary Match", f"{match_score.summary_match}%")
    
    # Matched skills
    if match_score.matched_skills:
        st.success(f"✅ Matched Skills: {', '.join(match_score.matched_skills)}")
    
    # Missing skills
    if match_score.missing_skills:
        st.warning(f"⚠️ Missing Skills: {', '.join(match_score.missing_skills)}")
    
    # Recommendations
    if match_score.recommendations:
        st.info("💡 Recommendations: " + " | ".join(match_score.recommendations))

def display_analysis(candidate: ResumeData, analysis: dict):
    """Display candidate analysis."""
    # Completeness score
    st.subheader("📊 Resume Completeness")
    st.progress(analysis['completeness_score'] / 100)
    st.write(f"**Score:** {analysis['completeness_score']}%")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("✅ Strengths")
        for strength in analysis['strengths']:
            st.success(f"• {strength}")
    
    with col2:
        st.subheader("⚠️ Weaknesses")
        for weakness in analysis['weaknesses']:
            st.warning(f"• {weakness}")
    
    st.subheader("📈 Additional Insights")
    col3, col4, col5 = st.columns(3)
    
    with col3:
        st.metric("Industry Fit", analysis['industry_fit'])
    with col4:
        st.metric("Experience Level", analysis['experience_level'])
    with col5:
        st.metric("Skill Diversity", f"{analysis['skill_diversity']}%")
    
    st.subheader("💡 Recommendations")
    for rec in analysis['recommendations']:
        st.info(f"• {rec}")

# Header
st.markdown('<h1 class="main-header">🤖 AI-Powered Recruitment Agent</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("📋 Navigation")
    page = st.radio(
        "Select a page:",
        ["🏠 Home", "📄 Parse Resume", "💼 Create Job Posting", "🎯 Match Candidates", "📊 Candidate Analysis", "❓ Interview Questions"]
    )
    
    st.markdown("---")
    st.markdown("### 📊 Statistics")
    st.metric("Resumes Loaded", len(st.session_state.resumes))
    st.metric("Job Postings", len(st.session_state.jobs))
    
    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.info("""
    This AI-powered recruitment agent helps you:
    - Parse and analyze resumes
    - Match candidates to job postings
    - Generate interview questions
    - Get AI-powered insights
    """)

# Home Page
if page == "🏠 Home":
    st.markdown("""
    ## Welcome to AI-Powered Recruitment Agent! 🎉
    
    This intelligent recruitment system helps streamline your hiring process with AI-powered analysis and matching.
    
    ### Features:
    
    #### 📄 Resume Parsing
    - Upload and parse resumes/CVs
    - Extract contact information, skills, experience, and education
    - Automatic data extraction and structuring
    
    #### 💼 Job Posting Management
    - Create and manage job postings
    - Define required and preferred skills
    - Set experience requirements
    
    #### 🎯 Intelligent Matching
    - AI-powered candidate-job matching
    - Multi-factor scoring (skills, experience, education)
    - Ranked candidate recommendations
    - Detailed match analysis
    
    #### 📊 Candidate Analysis
    - Comprehensive resume analysis
    - Strengths and weaknesses identification
    - Industry fit assessment
    - Improvement recommendations
    
    #### ❓ Interview Questions
    - AI-generated interview questions
    - Personalized based on resume and job match
    - Technical and behavioral questions
    
    ### Quick Start:
    1. **Parse Resumes**: Upload candidate resumes to extract information
    2. **Create Job Posting**: Define the job requirements
    3. **Match Candidates**: Get AI-powered matching scores and rankings
    4. **Analyze**: Review detailed candidate analysis
    5. **Interview**: Generate personalized interview questions
    
    ---
    """)
    
    # Quick stats
    if st.session_state.resumes or st.session_state.jobs:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📄 Recent Resumes")
            if st.session_state.resumes:
                for i, resume in enumerate(st.session_state.resumes[-3:], 1):
                    st.write(f"{i}. {resume.name or 'Unknown'}")
            else:
                st.write("No resumes loaded yet")
        
        with col2:
            st.subheader("💼 Job Postings")
            if st.session_state.jobs:
                for i, job in enumerate(st.session_state.jobs[-3:], 1):
                    st.write(f"{i}. {job.title}")
            else:
                st.write("No job postings created yet")

# Parse Resume Page
elif page == "📄 Parse Resume":
    st.markdown('<h2 class="section-header">📄 Parse Resume</h2>', unsafe_allow_html=True)
    
    st.write("Upload a resume or paste resume text to extract structured information.")
    
    tab1, tab2 = st.tabs(["📤 Upload File", "📝 Paste Text"])
    
    with tab1:
        uploaded_file = st.file_uploader(
            "Upload Resume (TXT, PDF, DOCX)",
            type=['txt', 'pdf', 'docx'],
            help="Upload a resume file to parse"
        )
        
        if uploaded_file is not None:
            # Read file content based on file type
            file_bytes = uploaded_file.read()
            resume_text = None
            
            if uploaded_file.type == "text/plain":
                resume_text = str(file_bytes, "utf-8")
            elif uploaded_file.type == "application/pdf":
                if PDF_AVAILABLE:
                    with st.spinner("Extracting text from PDF..."):
                        resume_text = extract_text_from_pdf(file_bytes)
                else:
                    st.error("PDF parsing library (PyPDF2) is not installed. Please install it using: pip install PyPDF2")
            elif uploaded_file.type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document":
                if DOCX_AVAILABLE:
                    with st.spinner("Extracting text from DOCX..."):
                        resume_text = extract_text_from_docx(file_bytes)
                else:
                    st.error("DOCX parsing library (python-docx) is not installed. Please install it using: pip install python-docx")
            else:
                st.warning(f"Unsupported file type: {uploaded_file.type}. Please use TXT, PDF, or DOCX files.")
            
            if resume_text:
                # Show extracted text preview
                with st.expander("📄 Preview Extracted Text", expanded=False):
                    st.text_area("Extracted Text:", resume_text[:1000] + ("..." if len(resume_text) > 1000 else ""), height=200, disabled=True)
                
                if st.button("Parse Resume", key="parse_upload"):
                    with st.spinner("Parsing resume..."):
                        resume_data = parser.parse(resume_text)
                        st.session_state.resumes.append(resume_data)
                        st.success("Resume parsed successfully!")
                        
                        # Display results
                        display_resume_data(resume_data)
            elif uploaded_file is not None:
                st.warning("Could not extract text from the file. Please try a different file or paste the text directly.")
    
    with tab2:
        resume_text = st.text_area(
            "Paste Resume Text:",
            height=300,
            placeholder="Paste the resume content here..."
        )
        
        if st.button("Parse Resume", key="parse_text"):
            if resume_text:
                with st.spinner("Parsing resume..."):
                    resume_data = parser.parse(resume_text)
                    st.session_state.resumes.append(resume_data)
                    st.success("Resume parsed successfully!")
                    
                    # Display results
                    display_resume_data(resume_data)
            else:
                st.warning("Please paste resume text first.")

# Create Job Posting Page
elif page == "💼 Create Job Posting":
    st.markdown('<h2 class="section-header">💼 Create Job Posting</h2>', unsafe_allow_html=True)
    
    with st.form("job_posting_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            job_title = st.text_input("Job Title *", placeholder="e.g., Senior Python Developer")
            company = st.text_input("Company", placeholder="Company Name")
            location = st.text_input("Location", placeholder="City, State/Country")
            experience_years = st.number_input("Required Experience (Years)", min_value=0, value=3, step=1)
        
        with col2:
            job_description = st.text_area(
                "Job Description *",
                height=200,
                placeholder="Enter detailed job description..."
            )
        
        st.markdown("### Skills Required")
        col3, col4 = st.columns(2)
        
        with col3:
            required_skills_text = st.text_area(
                "Required Skills (comma-separated) *",
                height=100,
                placeholder="Python, JavaScript, SQL, AWS"
            )
        
        with col4:
            preferred_skills_text = st.text_area(
                "Preferred Skills (comma-separated)",
                height=100,
                placeholder="Docker, Kubernetes, Machine Learning"
            )
        
        submitted = st.form_submit_button("Create Job Posting", use_container_width=True)
        
        if submitted:
            if job_title and job_description and required_skills_text:
                required_skills = [s.strip() for s in required_skills_text.split(',') if s.strip()]
                preferred_skills = [s.strip() for s in preferred_skills_text.split(',') if s.strip()] if preferred_skills_text else []
                
                job = JobPosting(
                    title=job_title,
                    description=job_description,
                    required_skills=required_skills,
                    preferred_skills=preferred_skills,
                    experience_years=experience_years,
                    location=location,
                    company=company
                )
                
                st.session_state.jobs.append(job)
                st.success(f"Job posting '{job_title}' created successfully!")
                
                # Display job posting
                display_job_posting(job)
            else:
                st.error("Please fill in all required fields (marked with *)")

# Match Candidates Page
elif page == "🎯 Match Candidates":
    st.markdown('<h2 class="section-header">🎯 Match Candidates to Jobs</h2>', unsafe_allow_html=True)
    
    if not st.session_state.resumes:
        st.warning("No resumes loaded. Please parse some resumes first.")
    elif not st.session_state.jobs:
        st.warning("No job postings created. Please create a job posting first.")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            selected_resumes = st.multiselect(
                "Select Candidates:",
                options=st.session_state.resumes,
                format_func=lambda r: r.name or "Unknown",
                default=st.session_state.resumes
            )
        
        with col2:
            selected_job = st.selectbox(
                "Select Job Posting:",
                options=st.session_state.jobs,
                format_func=lambda j: j.title
            )
        
        if st.button("Match Candidates", use_container_width=True):
            if selected_resumes and selected_job:
                with st.spinner("Matching candidates..."):
                    matches = matcher.rank_candidates(selected_resumes, selected_job)
                    
                    st.success(f"Matched {len(matches)} candidates!")
                    
                    # Display results
                    for i, (candidate, match_score) in enumerate(matches, 1):
                        with st.expander(f"#{i} {candidate.name or 'Unknown'} - Score: {match_score.overall_score}%", expanded=(i==1)):
                            display_match_results(candidate, match_score, selected_job)

# Candidate Analysis Page
elif page == "📊 Candidate Analysis":
    st.markdown('<h2 class="section-header">📊 Candidate Analysis</h2>', unsafe_allow_html=True)
    
    if not st.session_state.resumes:
        st.warning("No resumes loaded. Please parse some resumes first.")
    else:
        selected_resume = st.selectbox(
            "Select Candidate:",
            options=st.session_state.resumes,
            format_func=lambda r: r.name or "Unknown"
        )
        
        if st.button("Analyze Candidate", use_container_width=True):
            with st.spinner("Analyzing candidate..."):
                analysis = analyzer.analyze_resume(selected_resume)
                
                # Display analysis
                display_analysis(selected_resume, analysis)

# Interview Questions Page
elif page == "❓ Interview Questions":
    st.markdown('<h2 class="section-header">❓ Generate Interview Questions</h2>', unsafe_allow_html=True)
    
    if not st.session_state.resumes:
        st.warning("No resumes loaded. Please parse some resumes first.")
    elif not st.session_state.jobs:
        st.warning("No job postings created. Please create a job posting first.")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            selected_resume = st.selectbox(
                "Select Candidate:",
                options=st.session_state.resumes,
                format_func=lambda r: r.name or "Unknown"
            )
        
        with col2:
            selected_job = st.selectbox(
                "Select Job Posting:",
                options=st.session_state.jobs,
                format_func=lambda j: j.title
            )
        
        if st.button("Generate Questions", use_container_width=True):
            with st.spinner("Generating interview questions..."):
                match_score = matcher.match_candidate(selected_resume, selected_job)
                questions = analyzer.generate_interview_questions(selected_resume, selected_job, match_score)
                summary = analyzer.generate_candidate_summary(selected_resume, match_score)
                
                # Display summary
                st.subheader("📝 Candidate Summary")
                st.info(summary)
                
                st.markdown("---")
                
                # Display questions
                st.subheader("❓ Interview Questions")
                for i, question in enumerate(questions, 1):
                    st.write(f"**{i}.** {question}")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align: center; color: #666; padding: 2rem;'>"
    "AI-Powered Recruitment Agent v2.0.0 | Built with Streamlit"
    "</div>",
    unsafe_allow_html=True
)
