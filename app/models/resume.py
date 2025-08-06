# =============================================================================
# 📊 FASTAPI PYDANTIC MODELS - DATA VALIDATION & SERIALIZATION
# =============================================================================
# This module contains Pydantic models for FastAPI request/response validation
# FastAPI: Uses Pydantic for automatic data validation and serialization
# Pydantic: Python data validation library used by FastAPI

from pydantic import BaseModel, Field  # FastAPI: Pydantic for data validation
from typing import List, Optional
from datetime import datetime

# =============================================================================
# 📤 FASTAPI RESPONSE MODEL: RESUME UPLOAD RESPONSE
# =============================================================================
class ResumeUploadResponse(BaseModel):
    """
    FastAPI Response Model: Resume Upload Response
    
    This Pydantic model defines the structure of the API response
    FastAPI uses this model to:
    - Validate response data
    - Generate automatic API documentation
    - Serialize JSON responses
    """
    success: bool  # FastAPI: Boolean field for success status
    message: str   # FastAPI: String field for response message
    filename: str  # FastAPI: String field for uploaded filename
    parsed_data: Optional[dict] = None  # FastAPI: Optional dict for parsed resume data

# =============================================================================
# 📋 FASTAPI DATA MODEL: RESUME DATA STRUCTURE
# =============================================================================
class ResumeData(BaseModel):
    """
    FastAPI Data Model: Resume Data Structure
    
    This Pydantic model defines the structure of parsed resume data
    FastAPI uses this model to:
    - Validate parsed data structure
    - Generate API documentation
    - Ensure data consistency
    """
    # =============================================================================
    # 👤 PERSONAL INFORMATION FIELDS
    # =============================================================================
    name: Optional[str] = None      # FastAPI: Optional string for name
    email: Optional[str] = None     # FastAPI: Optional string for email
    phone: Optional[str] = None     # FastAPI: Optional string for phone
    
    # =============================================================================
    # 🎓 EDUCATION & EXPERIENCE FIELDS
    # =============================================================================
    education: Optional[List[str]] = None    # FastAPI: Optional list for education
    experience: Optional[List[str]] = None   # FastAPI: Optional list for experience
    projects: Optional[List[str]] = None     # FastAPI: Optional list for projects
    years_experience: Optional[str] = None   # FastAPI: Optional string for years of experience (e.g., "2 months", "1 year", "3 years")
    
    # =============================================================================
    # 🛠️ SKILLS & TECHNOLOGIES FIELDS
    # =============================================================================
    technical_skills: Optional[List[str]] = None        # FastAPI: Optional list for technical skills
    non_technical_skills: Optional[List[str]] = None    # FastAPI: Optional list for soft skills
    computer_languages: Optional[List[str]] = None      # FastAPI: Optional list for programming languages
    
    # =============================================================================
    # 🌍 ADDITIONAL INFORMATION FIELDS
    # =============================================================================
    languages: Optional[List[str]] = None    # FastAPI: Optional list for spoken languages
    hobbies: Optional[List[str]] = None      # FastAPI: Optional list for hobbies
    company: Optional[str] = None            # FastAPI: Optional string for company
    
    # =============================================================================
    # 📄 RAW DATA FIELDS
    # =============================================================================
    raw_text: Optional[str] = None          # FastAPI: Optional string for raw extracted text
    filename: str                           # FastAPI: Required string for filename
    
    # =============================================================================
    # ⏰ TIMESTAMP FIELD
    # =============================================================================
    uploaded_at: datetime = Field(default_factory=datetime.now)  # FastAPI: Auto-generated timestamp

# =============================================================================
# ❌ FASTAPI ERROR RESPONSE MODEL
# =============================================================================
class ErrorResponse(BaseModel):
    """
    FastAPI Error Response Model
    
    This Pydantic model defines the structure of error responses
    FastAPI uses this model to:
    - Standardize error responses
    - Generate error documentation
    - Ensure consistent error format
    """
    error: str    # FastAPI: String field for error type
    message: str  # FastAPI: String field for error message 