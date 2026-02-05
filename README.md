# AI-Powered Recruitment Agent

An intelligent recruitment system that uses AI-powered analysis to streamline the hiring process. Parse resumes, match candidates to jobs, generate interview questions, and get comprehensive candidate insights.

## 🚀 Features

### 📄 Resume Parsing
- **Automatic Extraction**: Parse resumes and extract structured information
- **Contact Information**: Extract name, email, phone automatically
- **Skills Detection**: Identify technical and soft skills
- **Experience Parsing**: Extract work history with titles, companies, and durations
- **Education Extraction**: Parse educational background
- **Summary Analysis**: Extract professional summaries and objectives

### 💼 Job Posting Management
- **Create Job Postings**: Define job requirements with detailed descriptions
- **Skills Specification**: Set required and preferred skills
- **Experience Requirements**: Specify years of experience needed
- **Multiple Postings**: Manage multiple job postings simultaneously

### 🎯 AI-Powered Matching
- **Intelligent Scoring**: Multi-factor matching algorithm
  - Skills matching (40% weight)
  - Experience matching (30% weight)
  - Education matching (15% weight)
  - Summary/description matching (15% weight)
- **Ranked Results**: Automatically rank candidates by match score
- **Detailed Analysis**: See matched skills, missing skills, and recommendations
- **Batch Processing**: Match multiple candidates to a job simultaneously

### 📊 Candidate Analysis
- **Completeness Score**: Assess resume completeness
- **Strengths Identification**: Highlight candidate strengths
- **Weaknesses Detection**: Identify areas for improvement
- **Industry Fit**: Determine industry alignment
- **Experience Level**: Classify as Entry/Junior/Mid/Senior
- **Skill Diversity**: Assess breadth of technical skills
- **Improvement Recommendations**: Get actionable suggestions

### ❓ Interview Questions Generator
- **Personalized Questions**: Generate questions based on resume and job match
- **Technical Questions**: Questions about matched skills and experience
- **Behavioral Questions**: Standard behavioral interview questions
- **Candidate Summary**: AI-generated candidate summary for interview prep

## 📦 Installation

```bash
pip install -r requirements.txt
```

## 🎮 Usage

### Launch the Streamlit Interface

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Using the Interface

1. **Parse Resumes**: 
   - Go to "Parse Resume" page
   - Upload a resume file or paste resume text
   - View extracted information

2. **Create Job Posting**:
   - Go to "Create Job Posting" page
   - Fill in job details, required skills, and description
   - Save the job posting

3. **Match Candidates**:
   - Go to "Match Candidates" page
   - Select candidates and a job posting
   - View ranked results with match scores

4. **Analyze Candidates**:
   - Go to "Candidate Analysis" page
   - Select a candidate
   - View comprehensive analysis and insights

5. **Generate Interview Questions**:
   - Go to "Interview Questions" page
   - Select a candidate and job posting
   - Get personalized interview questions

## 💻 Programmatic Usage

```python
from src import ResumeParser, JobMatcher, AIAnalyzer, JobPosting

# Parse a resume
parser = ResumeParser()
resume_data = parser.parse(resume_text)

# Create a job posting
job = JobPosting(
    title="Senior Python Developer",
    description="We are looking for an experienced Python developer...",
    required_skills=["Python", "Django", "PostgreSQL"],
    preferred_skills=["AWS", "Docker", "Kubernetes"],
    experience_years=5
)

# Match candidate to job
matcher = JobMatcher()
match_score = matcher.match_candidate(resume_data, job)

# Analyze candidate
analyzer = AIAnalyzer()
analysis = analyzer.analyze_resume(resume_data)

# Generate interview questions
questions = analyzer.generate_interview_questions(resume_data, job, match_score)
```

## 🏗️ Project Structure

```
Project_lab/
├── src/
│   ├── __init__.py
│   ├── resume_parser.py      # Resume parsing and extraction
│   ├── job_matcher.py         # AI-powered job matching
│   ├── ai_analyzer.py         # AI analysis and insights
│   ├── file_utils.py          # File utilities (legacy)
│   ├── data_utils.py          # Data utilities (legacy)
│   ├── string_utils.py        # String utilities (legacy)
│   └── validation.py          # Validation utilities (legacy)
├── tests/
│   ├── __init__.py
│   └── test_*.py              # Test files
├── app.py                      # Streamlit web interface
├── requirements.txt            # Dependencies
├── setup.py                    # Package setup
└── README.md                   # This file
```

## 🔧 Key Components

### ResumeParser
- Extracts structured data from resume text
- Identifies contact information, skills, experience, education
- Handles various resume formats

### JobMatcher
- Calculates multi-factor match scores
- Ranks candidates by suitability
- Provides detailed matching analysis
- Handles skill synonyms and variations

### AIAnalyzer
- Analyzes resume completeness and quality
- Identifies strengths and weaknesses
- Determines industry fit and experience level
- Generates personalized interview questions
- Creates candidate summaries

## 📊 Matching Algorithm

The matching system uses a weighted scoring approach:

- **Skills Match (40%)**: Compares candidate skills with required/preferred skills
- **Experience Match (30%)**: Evaluates years of experience vs. requirements
- **Education Match (15%)**: Assesses educational background
- **Summary Match (15%)**: Analyzes text similarity between resume and job description

## 🧪 Testing

Run the test suite:

```bash
pytest
```

Run with coverage:

```bash
pytest --cov=src --cov-report=html
```

## 📝 Example Workflow

1. **Upload Resumes**: Parse multiple candidate resumes
2. **Create Job Posting**: Define the position requirements
3. **Match Candidates**: Get ranked list of best matches
4. **Review Analysis**: Check detailed candidate analysis
5. **Generate Questions**: Create interview questions for top candidates
6. **Make Decision**: Use insights to make informed hiring decisions

## 🎯 Use Cases

- **Recruiters**: Quickly screen and rank candidates
- **HR Departments**: Standardize the hiring process
- **Hiring Managers**: Get data-driven candidate insights
- **Talent Acquisition**: Scale recruitment efforts
- **Interview Preparation**: Generate personalized questions

## 🔮 Future Enhancements

- PDF and DOCX file parsing
- Integration with job boards (LinkedIn, Indeed)
- Email notifications
- Candidate database storage
- Advanced NLP for better text analysis
- Machine learning model for improved matching
- Multi-language support

## 📄 License

This project is open source and available under the MIT License.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

**Built with ❤️ using Streamlit and Python**
