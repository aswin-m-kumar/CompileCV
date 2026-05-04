"""
LaTeX Service - Jinja2 template rendering with photo/link logic
Renders resume data into LaTeX source code
"""
import re
from jinja2 import Environment, FileSystemLoader, select_autoescape
from pathlib import Path
from schemas.resume_schema import ResumeData
from typing import Dict, Any


# LaTeX special character escape mapping
LATEX_ESCAPE = {
    '&': r'\&',
    '%': r'\%',
    '$': r'\$',
    '#': r'\#',
    '_': r'\_',
    '{': r'\{',
    '}': r'\}',
    '~': r'\textasciitilde{}',
    '^': r'\^{}',
    '\\': r'\textbackslash{}'
}


def escape_latex(text: str) -> str:
    """
    Escape LaTeX special characters to prevent compilation errors.
    Must be called on all user-provided strings before template rendering.
    
    Handles: & % $ # _ { } ~ ^ \
    Example: "R&D Engineer" → "R\\&D Engineer"
    """
    if not text:
        return text
    return re.sub(r'[&%$#_{}~^\\]', lambda m: LATEX_ESCAPE[m.group()], text)


class LaTeXService:
    """Service for rendering LaTeX from resume data"""
    
    def __init__(self):
        # Set up Jinja2 environment
        template_dir = Path(__file__).parent.parent / "templates"
        self.env = Environment(
            loader=FileSystemLoader(str(template_dir)),
            autoescape=select_autoescape(enabled_extensions=('j2',)),
            trim_blocks=True,
            lstrip_blocks=True
        )
    
    def render_resume(self, resume_data: ResumeData) -> str:
        """Render complete resume to LaTeX source"""
        template = self.env.get_template("ats_template.tex.j2")
        
        # Prepare context
        context = self._prepare_context(resume_data)
        
        # Render
        latex_source = template.render(**context)
        return latex_source
    
    def _prepare_context(self, resume_data: ResumeData) -> Dict[str, Any]:
        """Prepare template context with proper formatting and LaTeX escaping"""
        return {
            "name": escape_latex(resume_data.name),
            "email": escape_latex(resume_data.email),
            "phone": escape_latex(resume_data.phone or ""),
            "location": escape_latex(resume_data.location or ""),
            "summary": escape_latex(resume_data.summary or ""),
            "skills": [escape_latex(skill) for skill in (resume_data.skills or [])],
            "experience": [
                {
                    "company": escape_latex(exp.company),
                    "role": escape_latex(exp.role),
                    "start_date": escape_latex(exp.start_date),
                    "end_date": escape_latex(exp.end_date or "Present"),
                    "bullets": [escape_latex(b) for b in (exp.bullets or [escape_latex(exp.description)])],
                }
                for exp in resume_data.experience
            ],
            "projects": [
                {
                    "title": escape_latex(proj.title),
                    "tools": escape_latex(proj.tools),
                    "bullets": [escape_latex(b) for b in (proj.bullets or [escape_latex(proj.description)])],
                }
                for proj in (resume_data.projects or [])
            ],
            "education": [
                {
                    "institution": escape_latex(edu.institution),
                    "degree": escape_latex(edu.degree),
                    "field": escape_latex(edu.field),
                    "graduation_date": escape_latex(edu.graduation_date or ""),
                }
                for edu in (resume_data.education or [])
            ],
            "photo_url": resume_data.photo_url,  # URLs kept as-is for linking
            "linkedin_url": resume_data.linkedin_url,
            "portfolio_url": resume_data.portfolio_url,
            "has_links": bool(resume_data.linkedin_url or resume_data.portfolio_url),
        }


def get_latex_service() -> LaTeXService:
    """Get LaTeX service instance"""
    return LaTeXService()
