import json
from app.agents.resume_parser_agent import parse_resume
from app.agents.jd_parser_agent import parse_job_description
from app.services.vector_service import store_resume_vectors
from app.services.skill_match_service import (
    find_matching_skills,
    find_missing_skills
)
from app.services.ats_scan_score import calculate_ats_score
from app.services.resume_suggestion_service import generate_suggestions
from app.agents.resume_review_agent import review_resume


def run_full_analysis(resume_text, jd_text):
    """
    Orchestrates all ATS features into one comprehensive analysis.
    
    Flow:
    1. Parse Resume
    2. Parse Job Description
    3. Store Resume Vectors in ChromaDB
    4. Run Semantic Skill Matching
    5. Calculate ATS Score
    6. Generate Suggestions
    7. Run Resume Review
    
    Returns:
    {
        "parsed_resume": {},
        "parsed_jd": {},
        "ats_score": 85,
        "matched_skills": [],
        "missing_skills": [],
        "suggestions": [],
        "review": {}
    }
    """
    
    try:
        # Step 1: Parse Resume
        parsed_resume = parse_resume(resume_text)
        
        if not parsed_resume:
            raise ValueError("Resume parsing failed or returned empty result")
        
        # Step 2: Parse Job Description
        parsed_jd = parse_job_description(jd_text)
        
        if not parsed_jd:
            raise ValueError("JD parsing failed or returned empty result")
        
        # Step 3: Store Resume Vectors in ChromaDB
        store_resume_vectors(parsed_resume)
        
        # Step 4: Run Semantic Skill Matching
        resume_skills = parsed_resume.get("skills", [])
        jd_skills = parsed_jd.get("required_skills", []) or parsed_jd.get("required skills", [])
        
        matched_skills = find_matching_skills(
            resume_skills,
            jd_skills
        )
        
        missing_skills = find_missing_skills(
            resume_skills,
            jd_skills
        )
        
        # Step 5: Calculate ATS Score
        ats_result = calculate_ats_score(
            parsed_resume,
            parsed_jd
        )
        
        ats_score = ats_result["ats_score"]
        
        # Step 6: Generate Suggestions
        suggestions = generate_suggestions(
            ats_score,
            parsed_resume,
            parsed_jd
        )
        
        # Step 7: Run Resume Review
        review_text = review_resume(
            parsed_resume,
            parsed_jd
        )
        
        try:
            review = json.loads(review_text)
        except Exception:
            review = {"raw_review": review_text}
        
        # Final Response
        return {
            "parsed_resume": parsed_resume,
            "parsed_jd": parsed_jd,
            "ats_score": ats_score,
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "suggestions": suggestions,
            "review": review
        }
    
    except Exception as e:
        raise Exception(f"Full analysis failed: {str(e)}")
