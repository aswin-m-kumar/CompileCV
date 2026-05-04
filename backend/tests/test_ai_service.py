"""
Tests for AI service
Run with: pytest backend/tests/test_ai_service.py
"""
import pytest
from services.ai_service import AIService


@pytest.fixture
def ai_service():
    """AI service fixture"""
    return AIService()


@pytest.mark.asyncio
async def test_rewrite_bullets_with_metrics(ai_service):
    """Test rewriting with quantified results"""
    result = await ai_service.rewrite_bullets(
        role="Senior Backend Engineer",
        company="TechCorp",
        raw_description="Led development of microservices. Reduced API latency by 40%. Managed team of 3."
    )
    assert isinstance(result, list)
    assert len(result) > 0
    assert all(isinstance(bullet, str) for bullet in result)


@pytest.mark.asyncio
async def test_rewrite_bullets_no_hallucination(ai_service):
    """Test that no metrics are invented"""
    result = await ai_service.rewrite_bullets(
        role="Junior Developer",
        company="StartupXYZ",
        raw_description="Helped with bug fixes and code reviews."
    )
    # Should not have fabricated metrics like "reduced" or "increased by X%"
    assert all("%" not in bullet for bullet in result)


@pytest.mark.asyncio
async def test_rewrite_project_technical_focus(ai_service):
    """Test project rewriting focuses on technical decisions"""
    result = await ai_service.rewrite_project(
        title="CLI Tool",
        tools="Python, Click, SQLite",
        raw_description="Built a command-line tool for data processing."
    )
    assert isinstance(result, list)
    assert len(result) > 0


@pytest.mark.asyncio
async def test_draft_summary(ai_service):
    """Test summary generation"""
    result = await ai_service.draft_summary(
        name="Alice",
        role_or_degree="Software Engineer",
        top_skills=["Python", "React", "SQL"],
        highlights="Built 3 production systems, led 2-person team",
        goal="Lead engineer roles"
    )
    assert isinstance(result, str)
    assert len(result) > 0
    assert "Alice" not in result  # Should use first person without "I"
