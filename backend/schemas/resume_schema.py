"""
Pydantic schemas - contract layer between frontend and backend
"""
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime


class JobExperience(BaseModel):
    """Job experience entry"""
    company: str
    role: str
    start_date: str  # "YYYY-MM"
    end_date: Optional[str] = None  # None if current
    description: str  # Raw input from user
    bullets: Optional[List[str]] = None  # AI-generated bullets


class ProjectExperience(BaseModel):
    """Project experience entry"""
    title: str
    tools: str  # Comma-separated tech stack
    description: str  # Raw input from user
    bullets: Optional[List[str]] = None  # AI-generated bullets


class Education(BaseModel):
    """Education entry"""
    institution: str
    degree: str
    field: str
    graduation_date: Optional[str] = None  # "YYYY-MM"


class ResumeData(BaseModel):
    """Complete resume data"""
    user_id: str
    name: str
    email: str
    phone: Optional[str] = None
    location: Optional[str] = None
    summary: Optional[str] = None  # AI-drafted or user-provided
    
    skills: Optional[List[str]] = None
    experience: List[JobExperience] = []
    projects: Optional[List[ProjectExperience]] = []
    education: Optional[List[Education]] = []
    
    # Metadata
    template: str = "ats"  # "ats", "creative", "minimal" (others disabled)
    photo_url: Optional[str] = None
    linkedin_url: Optional[str] = None
    portfolio_url: Optional[str] = None


class ResumeSnapshot(BaseModel):
    """Resume version snapshot"""
    id: str
    user_id: str
    latex_content: str
    created_at: datetime


class BulletRewriteRequest(BaseModel):
    """Request to rewrite job duties into bullets"""
    role: str
    company: str
    raw_description: str


class ProjectRewriteRequest(BaseModel):
    """Request to rewrite project description into bullets"""
    title: str
    tools: str
    raw_description: str


class SummaryDraftRequest(BaseModel):
    """Request to draft a resume summary"""
    name: str
    role_or_degree: str
    top_skills: List[str]
    highlights: str  # Notable projects/experience as free text
    goal: Optional[str] = None  # Career goal/seeking clause


class GeneratePDFRequest(BaseModel):
    """Request to generate PDF from resume data"""
    resume_data: ResumeData
    include_snapshot: bool = True  # Save LaTeX snapshot to DB
