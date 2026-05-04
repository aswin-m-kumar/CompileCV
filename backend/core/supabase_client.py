"""
Supabase client singleton - single instance for the entire application
"""
from supabase import create_client, Client
from core.config import settings


class SupabaseClientManager:
    """Manages a singleton Supabase client"""
    _instance: Client = None
    
    @classmethod
    def get_client(cls) -> Client:
        """Get or create Supabase client"""
        if cls._instance is None:
            cls._instance = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)
        return cls._instance
    
    @classmethod
    def close(cls):
        """Close client connection if needed"""
        cls._instance = None


# Export convenience function
def get_supabase() -> Client:
    """Get Supabase client for use in routers and services"""
    return SupabaseClientManager.get_client()
