# =============================================================================
# 🚀 FASTAPI RESUME PARSER API - MAIN APPLICATION
# =============================================================================
# This is the main FastAPI application entry point
# FastAPI: Modern, fast web framework for building APIs with automatic documentation

from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware  # CORS: Cross-Origin Resource Sharing
import uvicorn  # ASGI server for running FastAPI applications
import os
from pathlib import Path

# Import our custom modules
from app.api.resume import router as resume_router  # FastAPI router for resume endpoints
from app.core.config import settings  # Configuration settings

# =============================================================================
# 🏗️ FASTAPI APPLICATION INITIALIZATION
# =============================================================================
# FastAPI: Creates a new FastAPI application instance
# - title: API title for documentation
# - description: API description for Swagger UI
# - version: API version for versioning
app = FastAPI(
    title="Resume Parser API",
    description="API for parsing resumes and extracting information using Computer Vision and NLP",
    version="1.0.0"
)

# =============================================================================
# 🔧 FASTAPI MIDDLEWARE CONFIGURATION
# =============================================================================
# CORS Middleware: Allows cross-origin requests from frontend applications
# This enables the API to be called from web browsers and other domains
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow all origins (configure for production)
    allow_credentials=True,  # Allow credentials (cookies, headers)
    allow_methods=["*"],  # Allow all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Allow all headers
)

# =============================================================================
# 📡 FASTAPI ROUTER INCLUSION
# =============================================================================
# Include our resume router with API versioning
# This adds all resume-related endpoints to the main application
app.include_router(resume_router, prefix="/api/v1")

# =============================================================================
# 🏥 FASTAPI HEALTH CHECK ENDPOINTS
# =============================================================================
@app.get("/")
async def root():
    """
    FastAPI Root Endpoint
    Returns a welcome message for the API
    """
    return {"message": "Resume Parser API is running!"}

@app.get("/health")
async def health_check():
    """
    FastAPI Health Check Endpoint
    Used to verify if the API is running properly
    """
    return {"status": "healthy"}

# =============================================================================
# 🚀 FASTAPI SERVER STARTUP
# =============================================================================
# Uvicorn: ASGI server for running FastAPI applications
# - host: Server host (0.0.0.0 = accessible from any IP)
# - port: Server port (8000)
# - reload: Auto-reload on code changes (development mode)
if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",  # FastAPI app instance
        host="0.0.0.0",
        port=8000,
        reload=True
    ) 