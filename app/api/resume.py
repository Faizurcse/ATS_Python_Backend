# =============================================================================
# 📡 FASTAPI RESUME UPLOAD ENDPOINTS
# =============================================================================
# This module contains FastAPI endpoints for resume upload and processing
# FastAPI: Modern web framework for building APIs with automatic request/response validation

from fastapi import APIRouter, File, UploadFile, HTTPException, Depends
from fastapi.responses import JSONResponse  # FastAPI response handling
import os
from typing import Optional

# Import our custom modules
from app.models.resume import ResumeUploadResponse, ErrorResponse  # Pydantic models for FastAPI
from app.services.resume_parser import resume_parser_service  # Resume parsing service
from app.core.config import settings  # Configuration settings

# =============================================================================
# 🏷️ FASTAPI ROUTER INITIALIZATION
# =============================================================================
# FastAPI Router: Groups related endpoints together
# tags: Organizes endpoints in Swagger UI documentation
router = APIRouter(tags=["resume"])

# =============================================================================
# 📤 FASTAPI RESUME UPLOAD ENDPOINT
# =============================================================================
@router.post("/upload", response_model=ResumeUploadResponse)
async def upload_resume(
    file: UploadFile = File(...)  # FastAPI: Automatic file upload handling
):
    """
    FastAPI Resume Upload Endpoint
    
    This endpoint accepts resume files and processes them using:
    - Computer Vision (OCR) for image files
    - NLP (Natural Language Processing) for text extraction
    - Document processing for PDF/DOCX files
    
    Supports: PDF, DOCX, DOC, TXT, RTF, PNG, JPG, JPEG, WEBP files
    """
    try:
        # =============================================================================
        # 🔍 FASTAPI FILE VALIDATION
        # =============================================================================
        # Validate file size using FastAPI's built-in file handling
        if file.size and file.size > settings.MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,  # FastAPI: HTTP status codes
                detail=f"File size too large. Maximum size is {settings.MAX_FILE_SIZE // (1024*1024)}MB"
            )
        
        # Validate file extension
        if not resume_parser_service.validate_file_extension(file.filename):
            allowed_extensions = ", ".join(settings.ALLOWED_EXTENSIONS)
            raise HTTPException(
                status_code=400,  # FastAPI: Bad request status code
                detail=f"Invalid file type. Allowed types: {allowed_extensions}"
            )
        
        # =============================================================================
        # 📁 FASTAPI FILE PROCESSING
        # =============================================================================
        # FastAPI: Read uploaded file content asynchronously
        file_content = await file.read()
        
        # Save file temporarily for processing
        file_path = resume_parser_service.save_uploaded_file(file_content, file.filename)
        
        try:
            # =============================================================================
            # 🧠 NLP & COMPUTER VISION PROCESSING
            # =============================================================================
            # This calls our resume parser service which uses:
            # - Computer Vision (OCR) for image files
            # - NLP (Regex patterns) for text extraction
            # - Document processing for various file types
            parsed_data = resume_parser_service.parse_resume(file_path, file.filename)
            
            # =============================================================================
            # 📤 FASTAPI RESPONSE
            # =============================================================================
            # FastAPI: Return structured JSON response using Pydantic models
            return ResumeUploadResponse(
                success=True,
                message="Resume parsed successfully",
                filename=file.filename,
                parsed_data=parsed_data
            )
            
        finally:
            # Clean up the uploaded file
            resume_parser_service.cleanup_file(file_path)
    
    except HTTPException:
        # FastAPI: Re-raise HTTP exceptions
        raise
    except Exception as e:
        # FastAPI: Handle unexpected errors with proper HTTP status codes
        raise HTTPException(
            status_code=500,  # FastAPI: Internal server error
            detail=f"Error processing resume: {str(e)}"
        )

# =============================================================================
# 🏥 FASTAPI HEALTH CHECK ENDPOINT
# =============================================================================
@router.get("/health")
async def health_check():
    """
    FastAPI Health Check Endpoint for Resume Service
    Used to verify if the resume parsing service is working
    """
    return {"status": "healthy", "service": "resume-parser"} 