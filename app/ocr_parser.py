# =============================================================================
# 🖥️ COMPUTER VISION OCR PARSER - IMAGE PROCESSING & TEXT EXTRACTION
# =============================================================================
# This module contains Computer Vision functions for extracting text from images
# Computer Vision Technologies Used:
# - OpenCV (cv2) for image processing and manipulation
# - Tesseract OCR for Optical Character Recognition
# - Pytesseract for Python integration with Tesseract

import pytesseract  # Python wrapper for Tesseract OCR
import cv2  # OpenCV for Computer Vision and image processing
from docx import Document
import os
import PyPDF2
import io
import docx2txt

# =============================================================================
# 🖼️ COMPUTER VISION: IMAGE TEXT EXTRACTION USING OCR
# =============================================================================
def extract_text_from_image(image_path):
    """
    Computer Vision Function: Extract text from images using OCR
    
    Computer Vision Pipeline:
    1. OpenCV: Load and preprocess image
    2. Tesseract OCR: Convert image to text
    3. Return extracted text for NLP processing
    
    Computer Vision Technologies:
    - OpenCV (cv2): Image loading and preprocessing
    - Tesseract OCR: Optical Character Recognition
    - Pytesseract: Python integration
    """
    # =============================================================================
    # 🖼️ COMPUTER VISION: OPENCV IMAGE LOADING
    # =============================================================================
    # Computer Vision: OpenCV loads the image file into memory
    # cv2.imread() reads various image formats (PNG, JPG, JPEG, WEBP)
    image = cv2.imread(image_path)
    
    # =============================================================================
    # 🔍 COMPUTER VISION: TESSERACT OCR TEXT EXTRACTION
    # =============================================================================
    # Computer Vision: Tesseract OCR converts image pixels to text
    # pytesseract.image_to_string() performs Optical Character Recognition
    # This is the core Computer Vision technology for image-to-text conversion
    text = pytesseract.image_to_string(image)
    
    return text

# =============================================================================
# 📄 DOCUMENT PROCESSING: PDF TEXT EXTRACTION
# =============================================================================
def extract_text_from_pdf(pdf_path):
    """
    Document Processing Function: Extract text from PDF files
    
    Uses PyPDF2 library for PDF document processing
    """
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF {pdf_path}: {e}")
        return ""

# =============================================================================
# 📝 DOCUMENT PROCESSING: DOCX TEXT EXTRACTION
# =============================================================================
def extract_text_from_docx(docx_path):
    """
    Document Processing Function: Extract text from DOCX files
    
    Uses python-docx library for Microsoft Word document processing
    """
    doc = Document(docx_path)
    return '\n'.join([para.text for para in doc.paragraphs])

# =============================================================================
# 📄 DOCUMENT PROCESSING: DOC TEXT EXTRACTION
# =============================================================================
def extract_text_from_doc(doc_path):
    """
    Document Processing Function: Extract text from DOC files
    
    Uses docx2txt library for Microsoft Word document processing
    """
    try:
        text = docx2txt.process(doc_path)
        return text
    except Exception as e:
        print(f"Error reading DOC {doc_path}: {e}")
        return ""

# =============================================================================
# 🔄 UNIFIED FILE PROCESSING WITH COMPUTER VISION & DOCUMENT PROCESSING
# =============================================================================
def extract_text_from_file(file_path):
    """
    Unified Text Extraction Function
    
    This function routes different file types to appropriate processing methods:
    - Computer Vision (OCR) for image files
    - Document Processing for PDF/DOCX/DOC files
    
    Computer Vision Technologies:
    - OpenCV + Tesseract OCR for image files (PNG, JPG, JPEG, WEBP)
    
    Document Processing Technologies:
    - PyPDF2 for PDF files
    - python-docx for DOCX files
    - docx2txt for DOC files
    """
    file_ext = file_path.lower()
    
    # =============================================================================
    # 🖼️ COMPUTER VISION: IMAGE PROCESSING WITH OCR
    # =============================================================================
    # Computer Vision: Use OpenCV + Tesseract OCR for image files
    # This is where Computer Vision technology is applied
    if file_ext.endswith(('.png', '.jpg', '.jpeg', '.webp')):
        # Computer Vision Pipeline: Image → OpenCV → Tesseract OCR → Text
        return extract_text_from_image(file_path)
    
    # =============================================================================
    # 📄 DOCUMENT PROCESSING: PDF FILES
    # =============================================================================
    elif file_ext.endswith('.pdf'):
        # Document Processing: PDF → PyPDF2 → Text
        return extract_text_from_pdf(file_path)
    
    # =============================================================================
    # 📝 DOCUMENT PROCESSING: DOCX FILES
    # =============================================================================
    elif file_ext.endswith('.docx'):
        # Document Processing: DOCX → python-docx → Text
        return extract_text_from_docx(file_path)
    
    # =============================================================================
    # 📄 DOCUMENT PROCESSING: DOC FILES
    # =============================================================================
    elif file_ext.endswith('.doc'):
        # Document Processing: DOC → docx2txt → Text
        return extract_text_from_doc(file_path)
    
    else:
        print(f"Unsupported file type: {file_path}")
        return ""
