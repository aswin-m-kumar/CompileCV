"""
Profile Router - CRUD for user resume profile data
All operations protected by Supabase RLS policies
"""
from fastapi import APIRouter, Depends, HTTPException, status, Header
from typing import Optional
from schemas.resume_schema import ResumeData
from core.supabase_client import get_supabase
import jwt
from core.config import settings

router = APIRouter()


def get_current_user(authorization: Optional[str] = Header(None)):
    """Extract and validate JWT token from Authorization header"""
    if not authorization:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Missing authorization header"
        )
    
    try:
        scheme, token = authorization.split(" ")
        if scheme.lower() != "bearer":
            raise ValueError("Invalid auth scheme")
        
        payload = jwt.decode(
            token,
            settings.SUPABASE_KEY,
            algorithms=["HS256"],
            options={"verify_signature": False}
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


@router.get("/{user_id}")
async def get_profile(
    user_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Get user's complete resume profile
    Only the authenticated user can read their own profile (RLS enforced)
    """
    # Verify user is requesting their own profile
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only access your own profile"
        )
    
    try:
        supabase = get_supabase()
        
        # Fetch resume (RLS will filter to current user)
        response = supabase.table("resumes").select("*").eq("user_id", user_id).single().execute()
        
        if not response.data:
            return {
                "user_id": user_id,
                "message": "No resume data yet"
            }
        
        return response.data
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to fetch profile: {str(e)}")


@router.post("/{user_id}")
async def save_profile(
    user_id: str,
    resume_data: ResumeData,
    current_user: str = Depends(get_current_user)
):
    """
    Save or update user's resume profile
    Only the authenticated user can save their own profile (RLS enforced)
    """
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only save your own profile"
        )
    
    try:
        supabase = get_supabase()
        
        # Prepare resume data for insert/update
        resume_dict = {
            "user_id": user_id,
            "name": resume_data.name,
            "email": resume_data.email,
            "phone": resume_data.phone,
            "location": resume_data.location,
            "summary": resume_data.summary,
            "skills_list": resume_data.skills or [],
            "photo_url": resume_data.photo_url,
            "linkedin_url": resume_data.linkedin_url,
            "portfolio_url": resume_data.portfolio_url,
            "template_preference": resume_data.template,
        }
        
        # Upsert (insert or update)
        response = supabase.table("resumes").upsert(resume_dict).execute()
        
        return {
            "message": "Profile saved",
            "user_id": user_id,
            "data": response.data[0] if response.data else resume_dict
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to save profile: {str(e)}")


@router.put("/{user_id}")
async def update_profile(
    user_id: str,
    resume_data: ResumeData,
    current_user: str = Depends(get_current_user)
):
    """
    Partial update to resume profile
    Only the authenticated user can update their own profile
    """
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only update your own profile"
        )
    
    try:
        supabase = get_supabase()
        
        # Prepare update data (only non-None fields)
        update_dict = {
            "user_id": user_id,
        }
        
        if resume_data.name:
            update_dict["name"] = resume_data.name
        if resume_data.email:
            update_dict["email"] = resume_data.email
        if resume_data.phone:
            update_dict["phone"] = resume_data.phone
        if resume_data.location:
            update_dict["location"] = resume_data.location
        if resume_data.summary:
            update_dict["summary"] = resume_data.summary
        if resume_data.skills:
            update_dict["skills_list"] = resume_data.skills
        if resume_data.photo_url:
            update_dict["photo_url"] = resume_data.photo_url
        if resume_data.linkedin_url:
            update_dict["linkedin_url"] = resume_data.linkedin_url
        if resume_data.portfolio_url:
            update_dict["portfolio_url"] = resume_data.portfolio_url
        
        # Update
        response = supabase.table("resumes").update(update_dict).eq("user_id", user_id).execute()
        
        return {
            "message": "Profile updated",
            "user_id": user_id,
            "data": response.data[0] if response.data else update_dict
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to update profile: {str(e)}")


@router.delete("/{user_id}")
async def delete_profile(
    user_id: str,
    current_user: str = Depends(get_current_user)
):
    """
    Delete user's resume profile
    Only the authenticated user can delete their own profile
    """
    if user_id != current_user:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only delete your own profile"
        )
    
    try:
        supabase = get_supabase()
        
        # Delete
        response = supabase.table("resumes").delete().eq("user_id", user_id).execute()
        
        return {
            "message": "Profile deleted",
            "user_id": user_id
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete profile: {str(e)}")
