"""
Tests for LaTeX service
Run with: pytest backend/tests/test_latex_service.py
"""
import pytest
from services.latex_service import LaTeXService, escape_latex
from schemas.resume_schema import ResumeData, JobExperience


@pytest.fixture
def latex_service():
    """LaTeX service fixture"""
    return LaTeXService()


def test_render_basic_resume(latex_service):
    """Test rendering a basic resume"""
    resume_data = ResumeData(
        user_id="test-user",
        name="John Doe",
        email="john@example.com",
        phone="555-1234",
        summary="Experienced engineer",
        skills=["Python", "React"],
        experience=[
            JobExperience(
                company="TechCorp",
                role="Senior Engineer",
                start_date="2020-01",
                end_date=None,
                description="Led projects",
                bullets=["Built microservices", "Mentored 3 engineers"]
            )
        ]
    )
    
    latex = latex_service.render_resume(resume_data)
    assert isinstance(latex, str)
    assert "\\documentclass" in latex
    assert "John Doe" in latex
    assert "TechCorp" in latex
    assert "Senior Engineer" in latex


def test_render_no_photo(latex_service):
    """Test that missing photo doesn't break rendering"""
    resume_data = ResumeData(
        user_id="test-user",
        name="Jane Smith",
        email="jane@example.com",
        photo_url=None,  # No photo
        experience=[]
    )
    
    latex = latex_service.render_resume(resume_data)
    assert isinstance(latex, str)
    assert "Jane Smith" in latex


def test_render_multiple_jobs(latex_service):
    """Test rendering multiple job experiences"""
    resume_data = ResumeData(
        user_id="test-user",
        name="Test User",
        email="test@example.com",
        experience=[
            JobExperience(
                company="Company A",
                role="Role A",
                start_date="2019-01",
                end_date="2020-12",
                description="",
                bullets=["Did something"]
            ),
            JobExperience(
                company="Company B",
                role="Role B",
                start_date="2021-01",
                end_date=None,
                description="",
                bullets=["Doing something"]
            ),
        ]
    )
    
    latex = latex_service.render_resume(resume_data)
    assert "Company A" in latex
    assert "Company B" in latex
    assert "Role A" in latex
    assert "Role B" in latex


def test_escape_latex_special_characters():
    """Test LaTeX escaping of special characters"""
    # Test individual characters
    assert escape_latex("R&D") == r"R\&D"
    assert escape_latex("100%") == r"100\%"
    assert escape_latex("$50") == r"\$50"
    assert escape_latex("Section #1") == r"Section \#1"
    assert escape_latex("var_name") == r"var\_name"
    assert escape_latex("{braces}") == r"\{braces\}"
    assert escape_latex("tilde~test") == r"tilde\textasciitilde{}test"
    assert escape_latex("caret^") == r"caret\^{}"
    assert escape_latex("back\\slash") == r"back\textbackslash{}slash"


def test_escape_latex_combined():
    """Test LaTeX escaping with multiple special characters"""
    # Real-world example: job title with special characters
    result = escape_latex("R&D Engineer @ C&C Systems")
    assert r"\&" in result
    assert "R" in result
    assert "D" in result


def test_escape_latex_none_and_empty():
    """Test LaTeX escaping with empty/None strings"""
    assert escape_latex("") == ""
    assert escape_latex(None) is None


def test_resume_with_special_chars_escapes():
    """Test that resume rendering escapes special characters in user input"""
    latex_service = LaTeXService()
    resume_data = ResumeData(
        user_id="test-user",
        name="John R&D Doe",
        email="john@example.com",
        summary="Expert in 100% automation",
        skills=["Python & C++", "AWS $solutions"],
        experience=[
            JobExperience(
                company="C&C Systems",
                role="Senior $Engineer #1",
                start_date="2020-01",
                end_date=None,
                description="Built systems",
                bullets=["R&D focus", "100% success rate"]
            )
        ]
    )
    
    latex = latex_service.render_resume(resume_data)
    
    # Verify special characters are escaped in output
    assert r"\&" in latex  # & should be escaped
    assert r"\%" in latex  # % should be escaped
    assert r"\$" in latex  # $ should be escaped
    assert r"\#" in latex  # # should be escaped
    
    # Verify unescaped versions are NOT in LaTeX (they would cause errors)
    # Note: some might appear in LaTeX commands, so we check for unescaped user input patterns
    assert "R&D" not in latex  # Should be "R\&D"
    assert "100%" not in latex  # Should be "100\%"
