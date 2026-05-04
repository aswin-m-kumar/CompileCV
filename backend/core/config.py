"""
Configuration management - centralized environment variables
"""
import os
from typing import Optional


class Settings:
    """Application settings from environment variables"""
    
    # Supabase
    SUPABASE_URL: str = os.getenv("SUPABASE_URL", "http://localhost:54321")
    SUPABASE_KEY: str = os.getenv("SUPABASE_KEY", "")
    SUPABASE_SERVICE_ROLE_KEY: str = os.getenv("SUPABASE_SERVICE_ROLE_KEY", "")
    
    # NVIDIA NIM
    NIM_API_KEY: str = os.getenv("NIM_API_KEY", "")
    NIM_API_BASE: str = os.getenv("NIM_API_BASE", "https://api.nvcf.nvidia.com/v2/nims")
    NIM_MODEL: str = os.getenv("NIM_MODEL", "meta/llama-3.1-70b-instruct")
    
    # JWT (Supabase handles this, but keep for reference)
    JWT_SECRET: Optional[str] = os.getenv("JWT_SECRET")
    
    # TeX Live (for PDF compilation)
    LATEX_COMPILER: str = os.getenv("LATEX_COMPILER", "pdflatex")
    
    # Environment
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    DEBUG: bool = ENVIRONMENT == "development"
    
    # CORS (overridden in main.py, kept here for reference)
    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:5173")
    
    @classmethod
    def validate(cls):
        """Validate required settings are present"""
        required = ["SUPABASE_URL", "SUPABASE_KEY", "NIM_API_KEY"]
        missing = [k for k in required if not getattr(cls, k)]
        if missing:
            raise ValueError(f"Missing required environment variables: {missing}")


settings = Settings()
