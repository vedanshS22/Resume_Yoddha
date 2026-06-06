# Full Analysis Endpoint Documentation

## Overview

The `/full-analysis` endpoint is a production-ready **master endpoint** that orchestrates all ATS (Applicant Tracking System) features into a single, comprehensive analysis flow.

**Endpoint:** `POST /full-analysis`

## Quick Start

```bash
curl -X POST http://localhost:8000/full-analysis \
  -F "resume_file=@resume.pdf" \
  -F "jd_text=<job_description_text>"
```

### Using Python

```python
import requests

with open("resume.pdf", "rb") as f:
    files = {"resume_file": f}
    data = {"jd_text": "Senior Python Developer..."}
    
    response = requests.post(
        "http://localhost:8000/full-analysis",
        files=files,
        data=data
    )
    
    result = response.json()
    print(f"ATS Score: {result['ats_score']}")
    print(f"Matched Skills: {result['matched_skills']}")
```

### Using JavaScript/Fetch

```javascript
const formData = new FormData();
formData.append("resume_file", fileInput.files[0]);
formData.append("jd_text", jobDescription);

const response = await fetch("http://localhost:8000/full-analysis", {
    method: "POST",
    body: formData
});

const result = await response.json();
console.log(`ATS Score: ${result.ats_score}`);
```

## Input Parameters

### Request Format: `multipart/form-data`

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `resume_file` | File | Yes | Resume document (PDF or DOCX) |
| `jd_text` | String | Yes | Job description text |

### Validation Rules

- **resume_file**: Must be `.pdf` or `.docx` format, non-empty
- **jd_text**: Must be non-empty string with valid content

## Response Format

Returns a comprehensive JSON object with the following structure:

```json
{
  "parsed_resume": {
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1-555-123-4567",
    "location": "San Francisco, CA",
    "linkedin": "linkedin.com/in/johndoe",
    "github": "github.com/johndoe",
    "skills": ["Python", "JavaScript", "React", "AWS"],
    "experience": ["5 years at Tech Corp", "2 years at StartUp Inc"],
    "projects": ["Weather App", "Task Manager"],
    "education": [{"degree": "B.S.", "field": "Computer Science", "university": "MIT", "year": "2019"}],
    "certifications": []
  },
  "parsed_jd": {
    "job_title": "Senior Software Engineer",
    "required_skills": ["Python", "JavaScript", "React", "AWS"],
    "preferred_skills": ["Docker", "Kubernetes"],
    "experience_required": "5+ years",
    "education_required": "Bachelor's degree",
    "responsibilities": [...],
    "qualifications": [...]
  },
  "ats_score": 85.71,
  "matched_skills": [
    "Python",
    "JavaScript",
    "React",
    "AWS"
  ],
  "missing_skills": [
    "Docker",
    "Kubernetes"
  ],
  "suggestions": [
    {
      "type": "ats_score",
      "message": "Resume is well optimized for the job description."
    },
    {
      "type": "missing_skill",
      "skill": "Docker",
      "message": "Add 'Docker' to your resume. This skill is present in the Job Description..."
    },
    {
      "type": "projects",
      "message": "Add more projects to demonstrate practical experience."
    }
  ],
  "review": {
    "ats_score_estimate": 85.71,
    "strengths": [
      "Strong technical skills match",
      "Relevant experience",
      "Good project portfolio"
    ],
    "weaknesses": [
      "Missing containerization skills",
      "Limited DevOps experience"
    ],
    "matched_skills": ["Python", "JavaScript", "React"],
    "missing_skills": ["Docker", "Kubernetes"],
    "missing_keywords": ["CI/CD", "Infrastructure"],
    "weak_points": ["Generic experience descriptions"],
    "project_improvements": ["Add more technical details"],
    "experience_improvements": ["Quantify achievements with metrics"],
    "ats_recommendations": ["Add missing keywords"],
    "recruiter_feedback": "Good resume overall..."
  }
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `parsed_resume` | Object | Complete extracted resume data |
| `parsed_jd` | Object | Complete extracted job description data |
| `ats_score` | Float | 0-100 score indicating resume match percentage |
| `matched_skills` | Array | Skills found in both resume and JD |
| `missing_skills` | Array | Skills in JD but missing from resume |
| `suggestions` | Array | Actionable recommendations to improve resume |
| `review` | Object | Detailed recruiter-style review with strengths/weaknesses |

## Error Responses

### 400 Bad Request

```json
{
  "detail": "Only PDF and DOCX files are allowed"
}
```

**Possible causes:**
- Invalid file format (not PDF/DOCX)
- Empty resume file
- Empty JD text
- Missing required parameters

### 500 Internal Server Error

```json
{
  "detail": "Analysis failed: [error message]"
}
```

**Possible causes:**
- File parsing errors
- LLM service unavailable
- Database connectivity issues

## Architecture

The endpoint follows a clean layered architecture:

```
┌─────────────────────────────────┐
│   POST /full-analysis API       │
│   (full_analysis_api.py)        │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│ Full Analysis Service           │
│ (full_analysis_service.py)      │
└────┬─────────────────────────────┘
     │
     ├──────► resume_parser_agent.py
     │
     ├──────► jd_parser_agent.py
     │
     ├──────► vector_service.py (store_resume_vectors)
     │
     ├──────► skill_match_service.py
     │
     ├──────► ats_scan_score.py
     │
     ├──────► resume_suggestion_service.py
     │
     └──────► resume_review_agent.py
```

### Processing Flow

The endpoint executes 7 sequential steps:

1. **Parse Resume** → Extract structured data (name, skills, experience, etc.)
2. **Parse JD** → Extract job requirements (title, required skills, responsibilities)
3. **Store in ChromaDB** → Create semantic embeddings for skills/experience
4. **Skill Matching** → Identify matched and missing skills using vector similarity
5. **ATS Scoring** → Calculate match percentage based on skill alignment
6. **Generate Suggestions** → Create recommendations to improve resume
7. **Review Resume** → Generate detailed recruiter-style feedback

## Status Codes

| Code | Status | Meaning |
|------|--------|---------|
| 200 | OK | Analysis completed successfully |
| 400 | Bad Request | Invalid input (missing/wrong file format) |
| 422 | Validation Error | Missing required parameters |
| 500 | Server Error | Processing failed |

## Performance Characteristics

- **Processing Time:** 15-60 seconds per analysis (depends on resume/JD length)
- **Concurrent Requests:** Supports multiple simultaneous analyses
- **Storage:** Uses ChromaDB for semantic search (optional, based on use case)

## Implementation Details

### Files Created

1. **app/services/full_analysis_service.py**
   - Orchestrates all existing services
   - Implements the 7-step analysis flow
   - Returns comprehensive result object

2. **app/api/full_analysis_api.py**
   - Defines the FastAPI endpoint
   - Handles file uploads (PDF/DOCX)
   - Validates inputs
   - Returns JSON response

### Key Design Principles

✓ **Reuses Existing Code** - No duplication of ATS logic, vector operations, or review logic
✓ **Clean Separation** - API handles HTTP concerns, Service handles business logic
✓ **Error Handling** - Comprehensive validation and error responses
✓ **Production Ready** - Proper async handling, timeouts, and error recovery
✓ **Backward Compatible** - All existing endpoints remain unchanged

## Integration with Existing Endpoints

The `/full-analysis` endpoint **complements** existing endpoints:

| Endpoint | Purpose | Data Flow |
|----------|---------|-----------|
| `/upload-resume` | Store resume files | Uploads to filesystem |
| `/parse-jd` | Parse JD only | Single-step operation |
| `/analyze` | Combined analysis | Resume text + JD text |
| `/ats-analysis` | Skill matching only | Requires pre-parsed data |
| `/review-resume` | Review only | Requires pre-parsed data |
| **/full-analysis** | **Complete workflow** | **File upload + full orchestration** |

## Usage Examples

### Example 1: Basic Usage

```python
import requests

response = requests.post(
    "http://localhost:8000/full-analysis",
    files={"resume_file": open("my_resume.pdf", "rb")},
    data={"jd_text": "We need a Python developer with 5+ years of experience..."}
)

result = response.json()
print(f"Match Score: {result['ats_score']}%")
```

### Example 2: Error Handling

```python
import requests

try:
    response = requests.post(
        "http://localhost:8000/full-analysis",
        files={"resume_file": open("resume.pdf", "rb")},
        data={"jd_text": job_description},
        timeout=120
    )
    
    if response.status_code == 200:
        result = response.json()
        # Process result
    else:
        print(f"Error {response.status_code}: {response.json()['detail']}")

except requests.Timeout:
    print("Request timed out - analysis took too long")
except requests.RequestException as e:
    print(f"Request failed: {e}")
```

### Example 3: Batch Processing

```python
import requests
from pathlib import Path

resume_files = Path("resumes").glob("*.pdf")
job_description = Path("job_description.txt").read_text()

for resume_file in resume_files:
    response = requests.post(
        "http://localhost:8000/full-analysis",
        files={"resume_file": open(resume_file, "rb")},
        data={"jd_text": job_description}
    )
    
    if response.status_code == 200:
        result = response.json()
        print(f"{resume_file.name}: {result['ats_score']}% match")
    else:
        print(f"{resume_file.name}: Failed")
```

## Testing

The repository includes test scripts:

- **test_full_analysis.py** - Tests the new endpoint with sample data
- **test_all_endpoints.py** - Verifies all endpoints are working

Run tests:

```bash
python test_full_analysis.py
python test_all_endpoints.py
```

## Monitoring & Logging

The endpoint logs:
- Request validation errors
- File parsing failures
- Analysis completion status
- Processing duration

Monitor logs at `backend/logs/` or your configured logging location.

## Future Enhancements

Potential improvements:
- Batch analysis endpoint for multiple resumes
- Webhook support for async processing
- Custom scoring algorithms
- Resume template recommendations
- Skills gap visualization
- Interview question generation

## Support

For issues or questions:
1. Check error response message in JSON
2. Review logs for detailed error context
3. Verify file format (PDF/DOCX)
4. Ensure JD text is non-empty
5. Check backend availability on port 8000

---

**Last Updated:** 2024
**API Version:** 1.0.0
**Endpoint Status:** Production Ready ✓
