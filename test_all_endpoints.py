#!/usr/bin/env python
"""
Test script to verify all existing endpoints are still working
"""
import json
from pathlib import Path

BASE_URL = "http://localhost:8000"

# Test endpoints
ENDPOINTS = [
    ("GET", "/", "Home endpoint"),
    ("POST", "/upload-resume", "Resume upload"),
    ("POST", "/parse-jd", "Parse JD"),
    ("POST", "/analyze", "Analyze endpoint"),
    ("POST", "/ats-analysis", "ATS Analysis"),
    ("POST", "/review-resume", "Review Resume"),
    ("POST", "/vector-test", "Vector Test"),
    ("POST", "/full-analysis", "Full Analysis (NEW)"),
]

def test_endpoints():
    """Test all endpoints"""
    import requests
    from docx import Document
    
    print("=" * 70)
    print("EXISTING ENDPOINTS TEST")
    print("=" * 70)
    
    # Test home endpoint
    print("\n1. Testing GET / (Home endpoint)")
    try:
        response = requests.get(f"{BASE_URL}/", timeout=5)
        if response.status_code == 200:
            print(f"   ✓ Home endpoint working: {response.json()}")
        else:
            print(f"   ✗ Home endpoint returned {response.status_code}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Create test files
    sample_resume_text = """
    John Doe
    john.doe@email.com | (555) 123-4567
    
    Skills: Python, JavaScript, React, FastAPI
    Experience: 5 years as Software Engineer
    """
    
    sample_jd_text = """
    Senior Software Engineer
    Required: Python, JavaScript, React, Docker
    """
    
    # Create DOCX file
    doc = Document()
    doc.add_paragraph(sample_resume_text)
    resume_path = Path("test_resume.docx")
    doc.save(resume_path)
    
    print("\n2. Testing POST /upload-resume")
    try:
        with open(resume_path, "rb") as f:
            files = {"file": f}
            response = requests.post(
                f"{BASE_URL}/upload-resume",
                files=files,
                timeout=30
            )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code != 200:
            print(f"      Response: {response.text[:200]}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n3. Testing POST /parse-jd")
    try:
        payload = {"jd_text": sample_jd_text}
        response = requests.post(
            f"{BASE_URL}/parse-jd",
            json=payload,
            timeout=30
        )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code == 200:
            print(f"      Response keys: {list(response.json().keys())}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n4. Testing POST /analyze (resume_text + jd_text)")
    try:
        payload = {
            "resume_text": sample_resume_text,
            "jd_text": sample_jd_text
        }
        response = requests.post(
            f"{BASE_URL}/analyze",
            json=payload,
            timeout=30
        )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code == 200:
            print(f"      Response keys: {list(response.json().keys())}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n5. Testing POST /ats-analysis")
    try:
        payload = {
            "parsed_resume": {"skills": ["Python", "JavaScript", "React"]},
            "parsed_jd": {"required_skills": ["Python", "JavaScript", "Docker"]}
        }
        response = requests.post(
            f"{BASE_URL}/ats-analysis",
            json=payload,
            timeout=30
        )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"      Matched: {result.get('matched_skills')}")
            print(f"      Missing: {result.get('missing_skills')}")
            print(f"      ATS Score: {result.get('ats_score')}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n6. Testing POST /review-resume")
    try:
        payload = {
            "parsed_resume": {"skills": ["Python", "JavaScript"]},
            "parsed_jd": {"required_skills": ["Python", "JavaScript", "Docker"]}
        }
        response = requests.post(
            f"{BASE_URL}/review-resume",
            json=payload,
            timeout=30
        )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code == 200:
            print(f"      Review generated successfully")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n7. Testing POST /vector-test")
    try:
        payload = {"query": "Python developer"}
        response = requests.post(
            f"{BASE_URL}/vector-test",
            json=payload,
            timeout=30
        )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    print("\n8. Testing POST /full-analysis (NEW ENDPOINT)")
    try:
        with open(resume_path, "rb") as f:
            files = {"resume_file": f}
            data = {"jd_text": sample_jd_text}
            response = requests.post(
                f"{BASE_URL}/full-analysis",
                files=files,
                data=data,
                timeout=120
            )
        status = "✓" if response.status_code == 200 else "✗"
        print(f"   {status} Status: {response.status_code}")
        if response.status_code == 200:
            result = response.json()
            print(f"      Keys: {list(result.keys())}")
            print(f"      ATS Score: {result.get('ats_score')}")
    except Exception as e:
        print(f"   ✗ Error: {e}")
    
    # Cleanup
    resume_path.unlink()
    
    print("\n" + "=" * 70)
    print("TEST COMPLETE")
    print("=" * 70)

if __name__ == "__main__":
    test_endpoints()
