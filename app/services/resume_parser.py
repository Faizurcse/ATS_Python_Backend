# =============================================================================
# 🧠 RESUME PARSER SERVICE - COMPUTER VISION & NLP INTEGRATION
# =============================================================================
# This service combines Computer Vision (OCR) and NLP (Natural Language Processing)
# to extract structured information from various resume formats

import os
import shutil
from pathlib import Path
from typing import Optional, Dict, Any
import sys

# Import from app folder
from app.parser_utils import (
    extract_name_email_phone, extract_education, extract_experience, 
    extract_projects, extract_languages, extract_hobbies, extract_company,
    extract_technical_skills, extract_non_technical_skills, extract_computer_languages
)
from app.database import insert_resume_data
from app.core.config import settings
from app.ocr_parser import extract_text_from_file as ocr_extract_text_from_file

# =============================================================================
# 📄 DOCUMENT PROCESSING LIBRARIES
# =============================================================================
# These libraries handle different file formats for text extraction
import PyPDF2  # For PDF text extraction
import docx2txt

class ResumeParserService:
    
    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(exist_ok=True)
    
    def save_uploaded_file(self, file_content: bytes, filename: str) -> str:
        """Save uploaded file to uploads directory"""
        file_path = self.upload_dir / filename
        with open(file_path, "wb") as f:
            f.write(file_content)
        return str(file_path)
    
    def validate_file_extension(self, filename: str) -> bool:
        """Validate if file extension is allowed"""
        file_ext = Path(filename).suffix.lower()
        return file_ext in settings.ALLOWED_EXTENSIONS
    
    # =============================================================================
    # 🖥️ COMPUTER VISION & DOCUMENT PROCESSING
    # =============================================================================
    def extract_text_from_file(self, file_path: str) -> str:
        """
        Extract text from different file types using Computer Vision and Document Processing
        
        This method handles:
        - Computer Vision (OCR) for image files (PNG, JPG, JPEG, WEBP)
        - Document processing for PDF, DOCX, DOC files
        - Direct text reading for TXT files
        """
        try:
            file_ext = Path(file_path).suffix.lower()
            
            # =============================================================================
            # 🖼️ COMPUTER VISION: IMAGE PROCESSING WITH OCR
            # =============================================================================
            # Use OCR for image files (PNG, JPG, JPEG, WEBP)
            if file_ext in ['.png', '.jpg', '.jpeg', '.webp']:
                return ocr_extract_text_from_file(file_path)
            
            # =============================================================================
            # 📄 DOCUMENT PROCESSING: PDF FILES
            # =============================================================================
            elif file_ext == '.pdf':
                return self._extract_text_from_pdf(file_path)
            
            # =============================================================================
            # 📝 DOCUMENT PROCESSING: DOCX FILES
            # =============================================================================
            elif file_ext == '.docx':
                return self._extract_text_from_docx(file_path)
            
            # =============================================================================
            # 📄 DOCUMENT PROCESSING: DOC FILES
            # =============================================================================
            elif file_ext == '.doc':
                return self._extract_text_from_doc(file_path)
            
            # =============================================================================
            # 📄 TXT PROCESSING (Direct Text Reading)
            # =============================================================================
            elif file_ext == '.txt':
                return self._extract_text_from_txt(file_path)
            
            # =============================================================================
            # 📄 RTF PROCESSING
            # =============================================================================
            elif file_ext == '.rtf':
                return self._extract_text_from_rtf(file_path)
            
            else:
                raise ValueError(f"Unsupported file type: {file_ext}")
                
        except Exception as e:
            raise Exception(f"Error reading file: {str(e)}")
    
    def _extract_text_from_pdf(self, file_path: str) -> str:
        """
        PDF Text Extraction using PyPDF2
        
        Computer Vision & Document Processing:
        - Reads PDF file structure
        - Extracts text from each page
        - Handles PDF formatting and layout
        """
        try:
            with open(file_path, 'rb') as file:
                pdf_reader = PyPDF2.PdfReader(file)
                text = ""
                for page in pdf_reader.pages:
                    text += page.extract_text() + "\n"
                return text
        except Exception as e:
            raise Exception(f"Error extracting text from PDF: {str(e)}")
    
    def _extract_text_from_docx(self, file_path: str) -> str:
        """
        DOCX Text Extraction using docx2txt
        
        Document Processing:
        - Reads Microsoft Word document structure
        - Extracts text while preserving formatting
        - Handles tables, lists, and complex layouts
        """
        try:
            return docx2txt.process(file_path)
        except Exception as e:
            raise Exception(f"Error extracting text from DOCX: {str(e)}")
    
    def _extract_text_from_doc(self, file_path: str) -> str:
        """
        DOC Text Extraction using docx2txt
        
        Document Processing:
        - Reads Microsoft Word document structure
        - Extracts text while preserving formatting
        """
        try:
            return docx2txt.process(file_path)
        except Exception as e:
            raise Exception(f"Error extracting text from DOC: {str(e)}")
    
    def _extract_text_from_txt(self, file_path: str) -> str:
        """
        TXT File Reading
        
        Simple text file processing:
        - Direct UTF-8 text reading
        - No special processing required
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            raise Exception(f"Error reading TXT file: {str(e)}")
    
    def _extract_text_from_rtf(self, file_path: str) -> str:
        """
        RTF File Reading
        
        Rich Text Format processing:
        - Basic RTF text extraction
        - Removes RTF formatting tags
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Basic RTF tag removal (simplified)
                import re
                # Remove RTF control words and braces
                text = re.sub(r'\\[a-z]+\d*', '', content)
                text = re.sub(r'[{}]', '', text)
                return text
        except Exception as e:
            raise Exception(f"Error reading RTF file: {str(e)}")
    
    # =============================================================================
    # 🧠 NLP (NATURAL LANGUAGE PROCESSING) INTEGRATION
    # =============================================================================
    def parse_resume(self, file_path: str, filename: str) -> Dict[str, Any]:
        """
        Main Resume Parsing Method - Combines Computer Vision & NLP
        
        Processing Pipeline:
        1. Computer Vision/Document Processing: Extract text from files
        2. NLP (Natural Language Processing): Parse structured information
        3. Database Storage: Store extracted data
        """
        try:
            # =============================================================================
            # 🖥️ STEP 1: COMPUTER VISION & DOCUMENT PROCESSING
            # =============================================================================
            # Extract text from file using Computer Vision (OCR) or Document Processing
            text = self.extract_text_from_file(file_path)
            if not text:
                raise ValueError("No text could be extracted from the file")
            
            # =============================================================================
            # 🧠 STEP 2: NLP (NATURAL LANGUAGE PROCESSING)
            # =============================================================================
            # Use NLP functions to extract structured information from text
            # These functions use regex patterns and keyword analysis
            
            # NLP: Extract personal information using regex patterns
            name, email, phone = extract_name_email_phone(text)
            
            # NLP: Extract education information using keyword analysis
            projects = extract_projects(text)
            education = extract_education(text)
            
            # NLP: Extract experience information using keyword analysis
            languages = extract_languages(text)
            hobbies = extract_hobbies(text)
            experience = extract_experience(text)
            
            # NLP: Extract company information using keyword analysis
            company = extract_company(text)
            
            # NLP: Extract skills information using keyword analysis
            technical_skills = extract_technical_skills(text)
            non_technical_skills = extract_non_technical_skills(text)
            computer_languages = extract_computer_languages(text)
            
            # =============================================================================
            # 📊 STEP 3: STRUCTURED DATA ORGANIZATION
            # =============================================================================
            # Organize extracted NLP data into structured format
            parsed_data = {
                "name": name,
                "email": email,
                "phone": phone,
                "projects": projects,
                "education": education,
                "languages": languages,
                "hobbies": hobbies,
                "experience": experience,
                "company": company,
                "technical_skills": technical_skills,
                "non_technical_skills": non_technical_skills,
                "computer_languages": computer_languages,
                "raw_text": text,
                "filename": filename
            }
            
            # =============================================================================
            # 💾 STEP 4: DATABASE STORAGE
            # =============================================================================
            # Store the NLP processed data in database
            insert_resume_data(
                name, email, phone, projects, education, languages, hobbies,
                experience, company, text, technical_skills, non_technical_skills, 
                computer_languages, filename
            )
            
            return parsed_data
            
        except Exception as e:
            raise Exception(f"Error parsing resume: {str(e)}")
    
    def cleanup_file(self, file_path: str):
        """Clean up uploaded file after processing"""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"Warning: Could not cleanup file {file_path}: {e}")

# =============================================================================
# 🚀 SERVICE INSTANCE CREATION
# =============================================================================
# Create service instance for FastAPI to use
resume_parser_service = ResumeParserService() 