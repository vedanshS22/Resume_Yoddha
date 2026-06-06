#!/usr/bin/env python
"""
Test script for the /full-analysis endpoint
"""
import requests
from pathlib import Path

# Test endpoint
BASE_URL = "http://localhost:8000"
ENDPOINT = "/full-analysis"

# Sample resume text (since we don't have a file, we'll create one)
SAMPLE_RESUME = """
John Doe
john.doe@email.com | (555) 123-4567 | linkedin.com/in/johndoe

SUMMARY
Experienced Software Engineer with 5 years of experience in full-stack web development.
Strong expertise in Python, JavaScript, and cloud technologies.

SKILLS
- Languages: Python, JavaScript, TypeScript, Java, SQL
- Frameworks: FastAPI, Django, React, Vue.js
- Databases: PostgreSQL, MongoDB, Redis
- Cloud: AWS, Google Cloud, Docker, Kubernetes
- Tools: Git, Jenkins, Jira

EXPERIENCE
Software Engineer | Tech Company | 2020-2024
- Developed REST APIs using Python and FastAPI
- Implemented microservices architecture with Docker and Kubernetes
- Led team of 3 engineers in building customer portal

Junior Developer | StartUp Inc | 2019-2020
- Built responsive web interfaces using React
- Worked with PostgreSQL and MongoDB databases
- Participated in agile development process

EDUCATION
B.S. in Computer Science | University | 2019

PROJECTS
- Weather App: Built with React and FastAPI, 2K+ GitHub stars
- Task Manager: Django + PostgreSQL application
"""

# Sample job description
SAMPLE_JD = """
Senior Full Stack Engineer

We are looking for a Senior Full Stack Engineer with expertise in:

Required Skills:
- 5+ years of software development experience
- Python and JavaScript/TypeScript expertise
- Experience with FastAPI or Django
- React or Vue.js frontend experience
- PostgreSQL and NoSQL databases
- Docker and Kubernetes
- AWS or Google Cloud
- Git version control
- REST API design

Responsibilities:
- Design and implement scalable backend services
- Build responsive web interfaces
- Lead code reviews and mentor junior developers
- Collaborate with product team on requirements
- Participate in architectural decisions

Nice to Have:
- GraphQL experience
- Microservices architecture experience
- Machine learning fundamentals
"""

def test_full_analysis():
    """Test the /full-analysis endpoint"""
    print("=" * 60)
    print("Testing /full-analysis Endpoint")
    print("=" * 60)
    
    # Create a sample DOCX file
    try:
        from docx import Document
        
        # Create temporary resume file
        doc = Document()
        doc.add_paragraph(SAMPLE_RESUME)
        resume_path = Path("test_resume.docx")
        doc.save(resume_path)
        
        print(f"✓ Created test resume: {resume_path}")
        
        # Prepare request
        with open(resume_path, "rb") as f:
            files = {"resume_file": f}
            data = {"jd_text": SAMPLE_JD}
            
            print(f"\nSending request to {BASE_URL}{ENDPOINT}...")
            
            # Make request
            response = requests.post(
                f"{BASE_URL}{ENDPOINT}",
                files=files,
                data=data,
                timeout=120
            )
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            print("\n✓ SUCCESS! Endpoint returned 200 OK")
            
            result = response.json()
            
            print("\n" + "=" * 60)
            print("Response Structure:")
            print("=" * 60)
            
            if "parsed_resume" in result:
                print(f"✓ parsed_resume: {type(result['parsed_resume']).__name__}")
                if result['parsed_resume']:
                    print(f"  - Skills: {len(result['parsed_resume'].get('skills', []))} found")
                    print(f"  - Experience: {len(result['parsed_resume'].get('experience', []))} found")
                    print(f"  - Projects: {len(result['parsed_resume'].get('projects', []))} found")
            
            if "parsed_jd" in result:
                print(f"✓ parsed_jd: {type(result['parsed_jd']).__name__}")
                if result['parsed_jd']:
                    print(f"  - Required Skills: {len(result['parsed_jd'].get('required_skills', []))} found")
            
            if "ats_score" in result:
                print(f"✓ ats_score: {result['ats_score']}")
            
            if "matched_skills" in result:
                print(f"✓ matched_skills: {len(result['matched_skills'])} skills matched")
                if result['matched_skills']:
                    print(f"  - {', '.join(result['matched_skills'][:3])}...")
            
            if "missing_skills" in result:
                print(f"✓ missing_skills: {len(result['missing_skills'])} skills missing")
                if result['missing_skills']:
                    print(f"  - {', '.join(result['missing_skills'][:3])}...")
            
            if "suggestions" in result:
                print(f"✓ suggestions: {len(result['suggestions'])} suggestions generated")
            
            if "review" in result:
                print(f"✓ review: {type(result['review']).__name__}")
                if isinstance(result['review'], dict):
                    print(f"  - Keys: {', '.join(result['review'].keys())}")
            
            print("\n" + "=" * 60)
            print("Full Response (formatted):")
            print("=" * 60)
            import json
            print(json.dumps(result, indent=2)[:1000] + "...")
            
        else:
            print(f"\n✗ ERROR: {response.status_code}")
            print(response.text)
        
        # Cleanup
        resume_path.unlink()
        print(f"\n✓ Cleaned up test file")
        
    except Exception as e:
        print(f"\n✗ Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_full_analysis()
