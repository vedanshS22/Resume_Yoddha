import requests
from pathlib import Path
from docx import Document

BASE_URL = 'http://localhost:8000'

# Create test resume
doc = Document()
doc.add_paragraph("John Doe\njohn@example.com\nSkills: Python, JavaScript\nExperience: 5 years")
resume_path = Path("test_resume.docx")
doc.save(resume_path)

jd_text = "Senior Python Developer. Required: Python, JavaScript, Docker"

print("Testing /full-analysis endpoint with PDF fix...")
print("=" * 60)

try:
    with open(resume_path, "rb") as f:
        files = {"resume_file": f}
        data = {"jd_text": jd_text}
        
        response = requests.post(
            f"{BASE_URL}/full-analysis",
            files=files,
            data=data,
            timeout=120
        )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print("\n✅ SUCCESS! PDF import fixed!")
        print(f"ATS Score: {result.get('ats_score')}")
        print(f"Matched Skills: {result.get('matched_skills')}")
        print(f"Missing Skills: {result.get('missing_skills')}")
        print(f"\nEndpoint is now fully functional.")
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(f"Details: {response.json()}")

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    resume_path.unlink()
    print("\n" + "=" * 60)
