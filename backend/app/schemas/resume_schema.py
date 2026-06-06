from pydantic import BaseModel
from typing import List, Optional


class CodingProfile(BaseModel):
    platform: str
    url: str


class Education(BaseModel):
    institution: str
    degree: str
    cgpa: Optional[str] = None
    graduationYear: Optional[str] = None


class Project(BaseModel):
    name: str
    technologies: List[str]


class Experience(BaseModel):
    company: str
    role: str
    duration: str
    achievements: List[str]


class ResumeSchema(BaseModel):

    name: str
    email: str
    phone: str
    location: str

    linkedin: str
    github: str
    portfolio: str

    coding_profiles: List[CodingProfile]

    skills: List[str]

    education: List[Education]

    projects: List[Project]

    experience: List[Experience]

    certifications: List[str]