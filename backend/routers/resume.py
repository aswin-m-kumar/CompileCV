"""
Resume Router - generate, compile, and rewrite endpoints
"""
from fastapi import APIRouter, HTTPException, status
from fastapi.responses import StreamingResponse
from schemas.resume_schema import (
    BulletRewriteRequest,
    ProjectRewriteRequest,
    SummaryDraftRequest,
    GeneratePDFRequest,
)
from services.ai_service import get_ai_service
from services.latex_service import get_latex_service
from services.pdf_service import get_pdf_service

router = APIRouter()


@router.post("/rewrite-bullets")
async def rewrite_bullets(request: BulletRewriteRequest):
    """
    AI-powered rewrite: job duties → resume bullets
    Returns list of bullet points
    """
    try:
        ai_service = get_ai_service()
        bullets = await ai_service.rewrite_bullets(
            role=request.role,
            company=request.company,
            raw_description=request.raw_description
        )
        return {"bullets": bullets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/rewrite-project")
async def rewrite_project(request: ProjectRewriteRequest):
    """
    AI-powered rewrite: project description → resume bullets
    Returns list of bullet points
    """
    try:
        ai_service = get_ai_service()
        bullets = await ai_service.rewrite_project(
            title=request.title,
            tools=request.tools,
            raw_description=request.raw_description
        )
        return {"bullets": bullets}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/draft-summary")
async def draft_summary(request: SummaryDraftRequest):
    """
    AI-powered draft: candidate data → resume summary
    Returns draft text (marked "AI Draft — edit before saving")
    """
    try:
        ai_service = get_ai_service()
        summary = await ai_service.draft_summary(
            name=request.name,
            role_or_degree=request.role_or_degree,
            top_skills=request.top_skills,
            highlights=request.highlights,
            goal=request.goal
        )
        return {"summary": summary, "is_draft": True}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/generate-pdf")
async def generate_pdf(request: GeneratePDFRequest):
    """
    Generate PDF from resume data
    Returns PDF binary or error with .tex + log excerpt
    """
    try:
        # Render LaTeX
        latex_service = get_latex_service()
        latex_source = latex_service.render_resume(request.resume_data)
        
        # Compile to PDF
        pdf_service = get_pdf_service()
        success, pdf_bytes, error_message = pdf_service.compile_latex_to_pdf(latex_source)
        
        if success:
            # Return PDF
            return StreamingResponse(
                iter([pdf_bytes]),
                media_type="application/pdf",
                headers={"Content-Disposition": "attachment; filename=resume.pdf"}
            )
        else:
            # Return error with .tex for debugging
            return {
                "error": error_message,
                "latex_source": latex_source,
                "latex_filename": "resume.tex"
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/save-snapshot")
async def save_snapshot(resume_data: dict):
    """
    Save LaTeX snapshot for versioning
    Requires authentication
    """
    # TODO: Insert into resume_snapshots table
    return {"message": "Snapshot saved", "snapshot_id": "placeholder"}
