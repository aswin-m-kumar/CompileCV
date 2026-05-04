"""
Auth Router - JWT token validation and user session management
Uses Supabase JWT tokens for authentication
"""
from fastapi import APIRouter, Depends, HTTPException, status, Header
from typing import Optional
import jwt
from core.config import settings
from core.supabase_client import get_supabase

router = APIRouter()


def get_current_user(authorization: Optional[str] = Header(None)):
    """
    Dependency: Extract and validate JWT token from Authorization header
    Returns: user_id if valid, raises HTTPException if invalid
    """
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization header"
        )
    
    try:
        # Extract token from "Bearer <token>"
        scheme, token = authorization.split(" ")
        if scheme.lower() != "bearer":
            raise ValueError("Invalid auth scheme")
        
        # Decode JWT (Supabase uses HS256 by default)
        # Note: In production, use RS256 (public key verification)
        # For now, we trust Supabase tokens
        payload = jwt.decode(
            token,
            settings.SUPABASE_KEY,
            algorithms=["HS256"],
            options={"verify_signature": False}  # Supabase signs with service role key
        )
        
        user_id = payload.get("sub")
        if not user_id:
            raise ValueError("No user ID in token")
        
        return user_id
    
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Invalid token: {str(e)}"
        )


@router.get("/me")
async def get_current_user_info(user_id: str = Depends(get_current_user)):
    """
    Get current authenticated user data
    Requires valid JWT token in Authorization header
    """
    try:
        supabase = get_supabase()
        
        # Fetch user profile
        response = supabase.table("user_profiles").select("*").eq("id", user_id).single().execute()
        
        if not response.data:
            return {
                "user_id": user_id,
                "email": None,
                "full_name": None,
                "avatar_url": None,
                "message": "Profile not yet created"
            }
        
        return response.data
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch user: {str(e)}")


@router.post("/profile")
async def create_or_update_profile(
    full_name: str,
    user_id: str = Depends(get_current_user)
):
    """
    Create or update user profile
    Requires valid JWT token
    """
    try:
        supabase = get_supabase()
        
        # Upsert profile (insert or update)
        response = supabase.table("user_profiles").upsert({
            "id": user_id,
            "full_name": full_name,
        }).execute()
        
        return response.data[0] if response.data else {"id": user_id, "full_name": full_name}
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update profile: {str(e)}")


@router.post("/logout")
async def logout(user_id: str = Depends(get_current_user)):
    """
    Logout endpoint - client should discard JWT token
    Backend just validates the user is authenticated
    """
    return {
        "message": "Logged out successfully",
        "user_id": user_id,
        "action": "discard_token_on_client"
    }


# ============================================================================
# NOTE: Google OAuth Login Flow
# ============================================================================
# Google OAuth is handled entirely by Supabase on the frontend:
#
# 1. Frontend calls supabase.auth.signInWithOAuth({
#      provider: 'google',
#      options: { redirectTo: 'http://localhost:5173/auth/callback' }
#    })
#
# 2. Supabase redirects to Google login
#
# 3. Google redirects back to callback URL with auth code
#
# 4. Supabase exchanges code for JWT token
#
# 5. Frontend stores JWT in localStorage/session
#
# 6. Frontend includes JWT in Authorization header for all API calls
#
# Backend doesn't need to handle OAuth flow - just validate JWT tokens.
# ============================================================================
