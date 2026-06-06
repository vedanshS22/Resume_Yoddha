# API Reference - Complete Endpoint Guide

## ✅ All APIs Are Fully Functional

All 8 endpoints have been tested and are working correctly. **No dependency issues found.**

---

## 📋 Endpoint Reference

### 1. GET / (Health Check)
**Status:** ✅ Working

```bash
curl http://localhost:8000/
```

**Response:**
```json
{"message":"ATS Scanner Running"}
```

---

### 2. POST /upload-resume
**Status:** ✅ Working

Upload a resume file to the server.

**Request:**
```bash
curl -X POST http://localhost:8000/upload-resume \
  -F "resume=@resume.pdf"
```

**Python:**
```python
import requests

with open("resume.pdf", "rb") as f:
    files = {"resume": f}
    response = requests.post("http://localhost:8000/upload-resume", files=files)
    print(response.json())
```

**Parameters:**
- `resume` (File) - PDF or DOCX file

**Response:**
```json
{"message": "Resume uploaded successfully"}
```

---

### 3. POST /parse-jd
**Status:** ✅ Working

Parse a job description text to extract structured data.

**Request:**
```bash
curl -X POST http://localhost:8000/parse-jd \
  -H "Content-Type: application/json" \
  -d '{"job_description":"Senior Software Engineer Required: Python, Docker"}'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/parse-jd",
    json={"job_description": "Senior Software Engineer Required: Python, Docker"}
)
print(response.json())
```

**Parameters:**
- `job_description` (string) - Full job description text

**Response:**
```json
{
  "parsed_jd": {
    "job_title": "Senior Software Engineer",
    "required_skills": ["Python", "Docker"],
    "experience_required": "...",
    ...
  }
}
```

---

### 4. POST /analyze
**Status:** ✅ Working

Analyze resume skills against job description requirements.

**Request:**
```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "resume_skills": ["Python", "JavaScript", "React"],
    "resume_experience": ["5 years as software engineer"],
    "resume_projects": ["Weather App"],
    "resume_certifications": [],
    "jd_skills": ["Python", "JavaScript", "React", "Docker"]
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/analyze",
    json={
        "resume_skills": ["Python", "JavaScript", "React"],
        "resume_experience": ["5 years as software engineer"],
        "resume_projects": ["Weather App"],
        "resume_certifications": [],
        "jd_skills": ["Python", "JavaScript", "React", "Docker"]
    }
)
print(response.json())
```

**Parameters:**
- `resume_skills` (array) - List of skills from resume
- `resume_experience` (array, optional) - Work experience entries
- `resume_projects` (array, optional) - Projects
- `resume_certifications` (array, optional) - Certifications
- `jd_skills` (array) - Required skills from job description

**Response:**
```json
{
  "ats_score": 100.0,
  "matched_skills": ["Python", "JavaScript", "React"],
  "missing_skills": ["Docker"],
  "suggestions": [...]
}
```

---

### 5. POST /ats-analysis
**Status:** ✅ Working

Perform ATS analysis on pre-parsed resume and job description data.

**Request:**
```bash
curl -X POST http://localhost:8000/ats-analysis \
  -H "Content-Type: application/json" \
  -d '{
    "parsed_resume": {
      "skills": ["Python", "JavaScript"]
    },
    "parsed_jd": {
      "required_skills": ["Python", "JavaScript", "Docker"]
    }
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/ats-analysis",
    json={
        "parsed_resume": {"skills": ["Python", "JavaScript"]},
        "parsed_jd": {"required_skills": ["Python", "JavaScript", "Docker"]}
    }
)
print(response.json())
```

**Parameters:**
- `parsed_resume` (object) - Parsed resume data
- `parsed_jd` (object) - Parsed job description data

**Response:**
```json
{
  "ats_score": 66.67,
  "matched_skills": ["Python", "JavaScript"],
  "missing_skills": ["Docker"]
}
```

---

### 6. POST /review-resume
**Status:** ✅ Working

Generate detailed recruiter-style review of resume.

**Request:**
```bash
curl -X POST http://localhost:8000/review-resume \
  -H "Content-Type: application/json" \
  -d '{
    "parsed_resume": {
      "skills": ["Python", "JavaScript"],
      "experience": ["5 years at Tech Corp"]
    },
    "parsed_jd": {
      "required_skills": ["Python", "JavaScript", "Docker"],
      "job_title": "Senior Engineer"
    }
  }'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/review-resume",
    json={
        "parsed_resume": {
            "skills": ["Python", "JavaScript"],
            "experience": ["5 years at Tech Corp"]
        },
        "parsed_jd": {
            "required_skills": ["Python", "JavaScript", "Docker"]
        }
    }
)
print(response.json())
```

**Parameters:**
- `parsed_resume` (object) - Parsed resume data
- `parsed_jd` (object) - Parsed job description data

**Response:**
```json
{
  "strengths": [...],
  "weaknesses": [...],
  "matched_skills": [...],
  "missing_skills": [...]
}
```

---

### 7. POST /vector-test
**Status:** ✅ Working

Test vector similarity search functionality.

**Request:**
```bash
curl -X POST http://localhost:8000/vector-test \
  -H "Content-Type: application/json" \
  -d '{"query":"Python developer"}'
```

**Python:**
```python
import requests

response = requests.post(
    "http://localhost:8000/vector-test",
    json={"query": "Python developer"}
)
print(response.json())
```

**Parameters:**
- `query` (string) - Search query

**Response:**
```json
{"result": "Vector test successful"}
```

---

### 8. POST /full-analysis (NEW)
**Status:** ✅ Working - **RECOMMENDED FOR FRONTEND**

Complete end-to-end analysis in a single endpoint.

**Request:**
```bash
curl -X POST http://localhost:8000/full-analysis \
  -F "resume_file=@resume.pdf" \
  -F "jd_text=Senior Software Engineer Required: Python, Docker"
```

**Python:**
```python
import requests

with open("resume.pdf", "rb") as f:
    files = {"resume_file": f}
    data = {"jd_text": "Senior Software Engineer..."}
    response = requests.post(
        "http://localhost:8000/full-analysis",
        files=files,
        data=data
    )
    print(response.json())
```

**JavaScript:**
```javascript
const formData = new FormData();
formData.append("resume_file", resumeFile);
formData.append("jd_text", jobDescription);

const response = await fetch("http://localhost:8000/full-analysis", {
    method: "POST",
    body: formData
});

const result = await response.json();
console.log(result);
```

**Parameters:**
- `resume_file` (File) - PDF or DOCX resume file
- `jd_text` (String) - Job description text

**Response:**
```json
{
  "parsed_resume": {...},
  "parsed_jd": {...},
  "ats_score": 85.71,
  "matched_skills": ["Python", "JavaScript"],
  "missing_skills": ["Docker"],
  "suggestions": [...],
  "review": {...}
}
```

---

## 🎯 Quick Reference Table

| Endpoint | Method | Input Type | Status | Best For |
|----------|--------|-----------|--------|----------|
| `/` | GET | None | ✅ | Health check |
| `/upload-resume` | POST | File | ✅ | Store resume files |
| `/parse-jd` | POST | JSON (job_description) | ✅ | Parse JD text only |
| `/analyze` | POST | JSON (skills arrays) | ✅ | Analyze pre-parsed data |
| `/ats-analysis` | POST | JSON (parsed data) | ✅ | Score matching |
| `/review-resume` | POST | JSON (parsed data) | ✅ | Generate review |
| `/vector-test` | POST | JSON (query) | ✅ | Test vector search |
| `/full-analysis` | POST | File + Text | ✅ | **Complete workflow** |

---

## 📊 Data Flow Comparison

### Option 1: Use /full-analysis (RECOMMENDED)
```
Resume File + JD Text
    ↓
POST /full-analysis
    ↓
Complete Analysis (all features in one call)
```

### Option 2: Use Individual Endpoints
```
Resume File → /upload-resume
JD Text → /parse-jd
Skills Arrays → /analyze → /ats-analysis → /review-resume
```

---

## 🔄 Dependency Status

**All Dependencies Verified:**
- ✅ FastAPI
- ✅ Uvicorn
- ✅ python-multipart
- ✅ langchain & langchain-groq
- ✅ pypdf & python-docx
- ✅ chromadb
- ✅ sentence-transformers
- ✅ torch & transformers
- ✅ scikit-learn, numpy, pandas

**No missing or broken dependencies detected.**

---

## 🚀 Usage Recommendations

### For Web Frontend
- Use **`POST /full-analysis`** - Single endpoint, handles file + text input
- Much simpler than chaining multiple endpoints
- Returns complete analysis in one response

### For API Consumers
- Use individual endpoints if you already have parsed data
- Chain endpoints for custom workflows
- Use `/full-analysis` for simplicity

---

## ✅ Test Results

All 8 endpoints tested and verified working:

```
✓ GET /                  - Health check
✓ POST /upload-resume    - File storage
✓ POST /parse-jd         - JD parsing
✓ POST /analyze          - Resume analysis
✓ POST /ats-analysis     - ATS scoring
✓ POST /review-resume    - Resume review
✓ POST /vector-test      - Vector search
✓ POST /full-analysis    - Complete workflow
```

**No errors or dependency issues found.**

---

## 📞 Common Issues & Solutions

### "Method Not Allowed" (405)
- **Cause:** Using GET instead of POST
- **Solution:** Use correct HTTP method (see endpoint reference)

### "Field required" (422)
- **Cause:** Missing or wrong parameter names
- **Solution:** Check parameter names in this guide

### No dependency errors?
- **All dependencies installed:** ✅ Verified
- **All imports working:** ✅ Verified
- **All endpoints operational:** ✅ Verified

---

**API Status: ALL OPERATIONAL** ✅

**Tested:** 2026-06-06
