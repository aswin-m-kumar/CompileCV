"""
AI Service - NVIDIA NIM API calls with strict no-hallucination constraints
Handles prompt templates for bullet rewriting, project descriptions, and summaries
"""
import httpx
from core.config import settings
from typing import List


# System prompts with strict rules
SYSTEM_PROMPT = """
You are a professional resume writer. Your only job is to rewrite raw job duties 
and project descriptions into concise, high-impact resume bullet points.

STRICT RULES:
- Use strong action verbs (Built, Designed, Reduced, Automated, Led, Optimized).
- Quantify results where the user has already provided numbers. Do NOT invent metrics.
- If no metric is provided, write the bullet without one. Never fabricate percentages, 
  user counts, or dollar values.
- Maximum 2 lines per bullet point.
- Do not add new responsibilities that were not mentioned by the user.
- Output ONLY the bullet points, one per line, starting with a dash (-).
- Do not include any preamble, explanation, or closing remarks.
- If the user's input is too vague to rewrite meaningfully, output it cleaned up as-is. 
  Never pad with generic filler phrases like 'contributed to team success' or 
  'worked in a fast-paced environment'.
"""

PROJECT_PROMPT = """
You are a professional resume writer focusing on technical projects.

STRICT RULES:
- Use strong action verbs (Built, Designed, Reduced, Automated, Led, Optimized).
- Quantify results where the user has already provided numbers. Do NOT invent metrics.
- If no metric is provided, write the bullet without one. Never fabricate percentages, 
  user counts, or dollar values.
- Maximum 2 lines per bullet point.
- Do not add new technical details that were not mentioned by the user.
- Output ONLY the bullet points, one per line, starting with a dash (-).
- Do not include any preamble, explanation, or closing remarks.
- If the user's input is too vague to rewrite meaningfully, output it cleaned up as-is. 
  Never pad with generic filler phrases.
"""

SUMMARY_PROMPT = """
You are writing a professional resume summary for a candidate.

STRICT RULES:
- Write 2-3 sentences in first person (no "I").
- Be specific to what the candidate provided. Do not invent achievements.
- Use action-oriented language and quantify where numbers were given.
- Never fabricate skills, roles, or experience not mentioned.
- If a career goal is provided, end with what they are seeking. Otherwise omit.
- Output ONLY the summary paragraph. No labels, no preamble.
- If the input is too vague to write meaningfully, output a cleaned-up version with 
  no generic filler phrases.
"""


class AIService:
    """Service for NIM API calls"""
    
    def __init__(self):
        self.api_key = settings.NIM_API_KEY
        self.api_base = settings.NIM_API_BASE
        self.model = settings.NIM_MODEL
        self.client = httpx.AsyncClient()
    
    async def rewrite_bullets(self, role: str, company: str, raw_description: str) -> List[str]:
        """Rewrite job duties into resume bullets"""
        user_prompt = f"""
Role: {role} at {company}
Raw input from user:
\"\"\"
{raw_description}
\"\"\"

Rewrite the above into 3-5 resume bullet points following the rules.
"""
        response_text = await self._call_nim(SYSTEM_PROMPT, user_prompt)
        return self._parse_bullets(response_text)
    
    async def rewrite_project(self, title: str, tools: str, raw_description: str) -> List[str]:
        """Rewrite project description into resume bullets"""
        user_prompt = f"""
Project: {title}
Tech stack: {tools}
Raw description from user:
\"\"\"
{raw_description}
\"\"\"

Rewrite into 2-3 resume bullet points. 
Focus on what was built, technical decisions made, and measurable outcomes if mentioned.
Follow the same rules: no invented metrics, action verbs, max 2 lines each.
"""
        response_text = await self._call_nim(PROJECT_PROMPT, user_prompt)
        return self._parse_bullets(response_text)
    
    async def draft_summary(
        self, 
        name: str, 
        role_or_degree: str, 
        top_skills: List[str], 
        highlights: str, 
        goal: str = None
    ) -> str:
        """Draft a professional resume summary"""
        skills_str = ", ".join(top_skills) if top_skills else "not provided"
        user_prompt = f"""
Candidate data:
- Name: {name}
- Current role/degree: {role_or_degree}
- Top skills: {skills_str}
- Notable projects/experience: {highlights}
{f'- Seeking: {goal}' if goal else ''}

Write a 2-3 sentence professional summary in first person (no "I").
Be specific to what they provided. Do not invent achievements.
{f'End with what they are seeking.' if goal else 'Do not add a generic closing.'}

Output ONLY the summary paragraph. No labels, no preamble.
"""
        response_text = await self._call_nim(SUMMARY_PROMPT, user_prompt)
        return response_text.strip()
    
    async def _call_nim(self, system_prompt: str, user_prompt: str) -> str:
        """Call NVIDIA NIM API"""
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "temperature": 0.3,  # Low temperature for consistency
            "top_p": 0.9,
            "max_tokens": 1024
        }
        
        response = await self.client.post(
            f"{self.api_base}/{self.model}/chat/completions",
            json=payload,
            headers=headers,
            timeout=30.0
        )
        response.raise_for_status()
        
        data = response.json()
        return data["choices"][0]["message"]["content"]
    
    @staticmethod
    def _parse_bullets(text: str) -> List[str]:
        """Parse bullet points from response text"""
        lines = text.strip().split("\n")
        bullets = [line.strip() for line in lines if line.strip().startswith("-")]
        # Remove leading dash and clean up
        return [bullet.lstrip("-").strip() for bullet in bullets]
    
    async def close(self):
        """Close HTTP client"""
        await self.client.aclose()


# Singleton instance
_ai_service = None


def get_ai_service() -> AIService:
    """Get AI service instance"""
    global _ai_service
    if _ai_service is None:
        _ai_service = AIService()
    return _ai_service
