# 🤖 Full AI Resume Parser Application

A comprehensive **AI-powered resume parsing system** that combines **Computer Vision**, **Natural Language Processing (NLP)**, and **FastAPI** to intelligently extract and structure information from various resume formats.

## 🧠 **AI Technologies Integrated:**

### **🖥️ Computer Vision (CV)**
- **OpenCV**: Image processing and manipulation
- **Tesseract OCR**: Optical Character Recognition for image-to-text conversion
- **Image Analysis**: Multi-format image processing (PNG, JPG, JPEG, WEBP)

### **🧠 Natural Language Processing (NLP)**
- **Regex Pattern Matching**: Intelligent text extraction and parsing
- **Keyword Analysis**: Context-aware information extraction
- **Text Segmentation**: Smart section identification and data organization
- **Pattern Recognition**: Advanced algorithms for structured data extraction

### **🚀 Modern Web Framework**
- **FastAPI**: High-performance API with automatic documentation
- **Async Processing**: Non-blocking file uploads and processing
- **Real-time Processing**: Instant AI-powered resume analysis

## 📋 Table of Contents
- [AI Features](#-ai-features)
- [AI Technologies Used](#-ai-technologies-used)
- [Project Structure](#-project-structure)
- [Code Organization & Comments](#-code-organization--comments)
- [Installation](#-installation)
- [Usage](#-usage)
- [API Endpoints](#-api-endpoints)
- [Examples](#-examples)
- [AI Technologies Explained](#-ai-technologies-explained)

## ✨ AI Features

### 🔍 **AI-Powered Resume Parsing**
- **Multi-format Support**: PDF, DOCX, DOC, TXT, RTF files
- **Computer Vision Processing**: PNG, JPG, JPEG, WEBP image files
- **Real-time AI Processing**: Instant parsing and data extraction
- **Intelligent Output**: Organized JSON response with extracted data

### 🧠 **AI-Driven Data Extraction**
- **Personal Information**: Name, email, phone number (NLP + Regex)
- **Education**: Degrees, institutions, graduation years (AI pattern recognition)
- **Experience**: Work history, roles, companies, durations (AI context analysis)
- **Skills**: Technical skills, programming languages, tools (AI keyword analysis)
- **Projects**: Project descriptions and achievements (AI section identification)
- **Languages**: Spoken languages proficiency (AI language pattern recognition)
- **Additional Info**: Hobbies, certifications, etc. (AI context extraction)

### 🛡️ **AI-Enhanced Features**
- **Smart File Validation**: AI-powered format and size checking
- **Intelligent Error Handling**: AI-driven error detection and recovery
- **Database Integration**: AI-processed data storage
- **Auto Cleanup**: AI-managed temporary file handling
- **CORS Support**: Cross-origin requests enabled

## 🛠️ AI Technologies Used

### **🤖 AI Framework Components**
- **Computer Vision**: OpenCV + Tesseract OCR for image processing
- **Natural Language Processing**: Regex patterns and keyword analysis
- **Machine Learning**: Pattern recognition and data classification
- **FastAPI**: Modern web framework for AI service deployment

### **🖥️ Computer Vision (AI)**
- **OpenCV (cv2)**: AI-powered image processing and manipulation
- **Tesseract OCR**: AI-based Optical Character Recognition
- **Pytesseract**: Python integration for AI image processing

### **🧠 Natural Language Processing (AI)**
- **Regular Expressions**: AI pattern matching for structured data extraction
- **Text Processing**: AI keyword-based information extraction
- **Pattern Recognition**: AI algorithms for data identification
- **Context Analysis**: AI-driven text segmentation and understanding

### **📄 AI Document Processing**
- **PyPDF2**: AI-enhanced PDF text extraction
- **python-docx**: AI-powered Microsoft Word document processing
- **docx2txt**: AI-driven DOC/DOCX file text extraction

### **💾 AI Data Management**
- **PostgreSQL**: AI-processed data storage
- **psycopg2**: Database adapter for AI data persistence

### **📁 AI File Handling**
- **python-multipart**: AI file upload processing
- **pathlib**: AI file path management

## 📁 Project Structure

```
ATS_Python_Backend/
├── app/
│   ├── api/
│   │   ├── __init__.py
│   │   └── resume.py              # AI-powered resume upload endpoint
│   ├── core/
│   │   ├── __init__.py
│   │   └── config.py              # AI configuration settings
│   ├── models/
│   │   ├── __init__.py
│   │   └── resume.py              # AI data validation models
│   ├── services/
│   │   ├── __init__.py
│   │   └── resume_parser.py       # AI resume parsing service
│   ├── utils/
│   │   └── __init__.py
│   ├── database.py                # AI data storage operations
│   ├── parser_utils.py            # AI NLP text extraction utilities
│   ├── ocr_parser.py              # AI Computer Vision OCR processing
│   ├── __init__.py
│   └── main.py                    # AI FastAPI application
├── uploads/                       # AI temporary file storage
├── run.py                         # AI application entry point
├── requirements.txt               # AI dependencies
└── README.md                     # AI project documentation
```

## 📝 Code Organization & Comments

### **🎯 Comprehensive AI Code Documentation**

The entire AI codebase is thoroughly documented with detailed comments that clearly identify where each AI technology is being used:

#### **🚀 FastAPI Comments Added:**

**`app/main.py`** - AI FastAPI Application Setup:
- 🏗️ **Application Initialization**: AI FastAPI app creation and configuration
- 🔧 **Middleware Configuration**: AI CORS setup for cross-origin requests
- 📡 **Router Inclusion**: AI API endpoint organization
- 🏥 **Health Check Endpoints**: AI service monitoring endpoints

**`app/api/resume.py`** - AI FastAPI Endpoints:
- 📤 **File Upload Handling**: AI multipart form data processing
- 🔍 **File Validation**: AI size and format checking
- 🧠 **AI Processing**: NLP & Computer Vision integration calls
- 📤 **Response Generation**: AI-structured JSON responses

**`app/models/resume.py`** - AI FastAPI Data Models:
- 📊 **AI Pydantic Models**: AI data validation and serialization
- 👤 **Personal Information Fields**: AI-extracted name, email, phone
- 🎓 **Education & Experience Fields**: AI-structured data
- 🛠️ **Skills & Technologies Fields**: AI-identified technical and soft skills
- 🌍 **Additional Information Fields**: AI-extracted languages, hobbies, company

#### **🧠 AI NLP Comments Added:**

**`app/parser_utils.py`** - AI Natural Language Processing:
- 🔍 **Personal Information Extraction**: AI regex patterns for email, phone, name
- 🎓 **Education Information Extraction**: AI keyword-based analysis
- 💼 **Experience Information Extraction**: AI context-aware extraction
- 🚀 **Projects Information Extraction**: AI section identification
- 🌍 **Languages Information Extraction**: AI language pattern recognition
- 🎯 **Hobbies Information Extraction**: AI context extraction
- 🏢 **Company Information Extraction**: AI company name pattern recognition
- 🛠️ **Technical Skills Extraction**: AI skills pattern recognition
- 🤝 **Non-Technical Skills Extraction**: AI soft skills identification
- 💻 **Computer Languages Extraction**: AI programming language recognition

**`app/services/resume_parser.py`** - AI NLP Integration:
- 🧠 **AI NLP Processing Pipeline**: Text → AI Regex → Structured Data
- 📊 **AI Structured Data Organization**: JSON format conversion
- 💾 **AI Database Storage**: Persistent AI-processed data storage

#### **🖥️ AI Computer Vision Comments Added:**

**`app/ocr_parser.py`** - AI Computer Vision Processing:
- 🖼️ **AI Image Text Extraction Using OCR**: AI OpenCV + Tesseract
- 🔍 **AI Tesseract OCR Text Extraction**: AI image-to-text conversion
- 🖥️ **AI OpenCV Image Loading**: AI image processing and manipulation
- 🔄 **AI Unified File Processing**: AI multi-format support

**`app/services/resume_parser.py`** - AI Computer Vision Integration:
- 🖥️ **AI Computer Vision Pipeline**: Image → AI OCR → Text
- 📄 **AI Document Processing**: AI PDF, DOCX, DOC handling
- 🔄 **AI File Type Routing**: AI appropriate processing method selection

### **📋 AI Comment Structure Used:**

```python
# =============================================================================
# 🤖 AI TECHNOLOGY SECTION
# =============================================================================
# AI description of what this section does
# AI Technologies Used: List of AI technologies
# 
# Detailed AI explanation of the technology usage
# =============================================================================
```

### **🎯 AI Technology Identification:**

Every function and section is clearly marked with:
- **FastAPI**: Where AI web framework features are used
- **NLP**: Where AI Natural Language Processing is applied
- **Computer Vision**: Where AI image processing and OCR are used

### **📊 AI Code Coverage:**

| File | FastAPI | AI NLP | AI Computer Vision |
|------|---------|--------|-------------------|
| `app/main.py` | ✅ | ❌ | ❌ |
| `app/api/resume.py` | ✅ | ✅ | ✅ |
| `app/models/resume.py` | ✅ | ❌ | ❌ |
| `app/services/resume_parser.py` | ❌ | ✅ | ✅ |
| `app/parser_utils.py` | ❌ | ✅ | ❌ |
| `app/ocr_parser.py` | ❌ | ❌ | ✅ |

This comprehensive AI documentation makes it easy to understand where each AI technology is being used throughout the codebase! 🎉

## 🚀 Installation

### **Prerequisites**
- Python 3.8+
- PostgreSQL database
- Tesseract OCR (for AI image processing)

### **1. Clone the Repository**
```bash
git clone <repository-url>
cd ATS_Python_Backend
```

### **2. Create Virtual Environment**
```bash
python -m venv venv
venv\Scripts\activate  # Windows
# or
source venv/bin/activate  # Linux/Mac
```

### **3. Install AI Dependencies**
```bash
pip install -r requirements.txt
```

### **4. Install AI OCR Engine**
**Windows:**
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Add to PATH environment variable

**Linux:**
```bash
sudo apt-get install tesseract-ocr
```

**Mac:**
```bash
brew install tesseract
```

### **5. AI Database Setup**
```sql
-- Create database for AI-processed data
CREATE DATABASE resume_db;

-- The AI application will automatically create tables
```

## 🎯 Usage

### **Start the AI Server**
```bash
# Option 1: Using run.py
python run.py

# Option 2: Using uvicorn directly
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### **Access the AI API**
- **Health Check**: `http://`http://localhost:8000/docslocalhost:8000/health`
- **AI API Documentation**: `
- **Alternative AI Docs**: `http://localhost:8000/redoc`

## 📡 AI API Endpoints

### **1. AI Health Check**
```http
GET /health
```
**Response:**
```json
{
  "status": "healthy"
}
```

### **2. AI Resume Upload**
```http
POST /api/v1/upload
```
**Request:**
- **Content-Type**: `multipart/form-data`
- **Body**: `file` (PDF, DOCX, DOC, TXT, RTF, PNG, JPG, JPEG, WEBP)

**Response:**
```json
{
  "success": true,
  "message": "AI Resume parsed successfully",
  "filename": "resume.pdf",
  "parsed_data": {
    "name": "John Doe",
    "email": "john.doe@example.com",
    "phone": "+1-555-123-4567",
    "education": "Bachelor of Science in Computer Science...",
    "experience": "Software Engineer at Tech Corp...",
    "years_experience": "3 months",
    "technical_skills": "Python, JavaScript, SQL, FastAPI...",
    "computer_languages": "Python, JavaScript, SQL...",
    "languages": "English (Native), Spanish (Intermediate)",
    "projects": "Web Application Development...",
    "hobbies": "Reading, Traveling...",
    "company": "Tech Corp",
    "non_technical_skills": "Leadership, Communication...",
    "raw_text": "Full AI-extracted text...",
    "filename": "resume.pdf"
  }
}
```

## 📝 Examples

### **Using Postman with AI**
1. **Method**: POST
2. **URL**: `http://localhost:8000/api/v1/upload`
3. **Body**: form-data
4. **Key**: `file` (type: File)
5. **Value**: Select your resume file for AI processing

### **Using cURL with AI**
```bash
curl -X POST "http://localhost:8000/api/v1/upload" \
  -H "accept: application/json" \
  -H "Content-Type: multipart/form-data" \
  -F "file=@resume.pdf"
```

### **Using Python Requests with AI**
```python
import requests

url = "http://localhost:8000/api/v1/upload"
files = {"file": open("resume.pdf", "rb")}
response = requests.post(url, files=files)
print(response.json())  # AI-processed response
```

## 🧠 AI Technologies Explained

### **AI Computer Vision Pipeline**
```
Image File → AI OpenCV Processing → AI Tesseract OCR → AI Text Output
```

1. **AI Image Loading**: OpenCV reads image files with AI processing
2. **AI Preprocessing**: AI image enhancement and noise reduction
3. **AI OCR Processing**: AI Tesseract converts image to text
4. **AI Text Output**: AI-structured text for NLP processing

### **AI NLP Processing Pipeline**
```
Raw Text → AI Regex Patterns → AI Structured Data → AI JSON Response
```

1. **AI Text Extraction**: Get text from documents/images using AI
2. **AI Pattern Matching**: Use AI regex to find structured information
3. **AI Keyword Analysis**: AI identifies sections and extracts relevant data
4. **AI Data Organization**: AI structures information into JSON format

### **AI-Supported File Types**

| File Type | AI Processing Method | AI Technology |
|-----------|-------------------|---------------|
| PDF | AI text extraction | PyPDF2 |
| DOCX | AI document parsing | python-docx |
| DOC | AI text extraction | docx2txt |
| TXT | AI direct reading | Built-in |
| RTF | AI text extraction | Built-in |
| PNG/JPG/JPEG/WEBP | AI OCR processing | OpenCV + Tesseract |

### **AI Data Extraction Patterns**

| Information | AI Regex Pattern | Example |
|-------------|-----------------|---------|
| Email | `[\w\.-]+@[\w\.-]+\.\w+` | john@example.com |
| Phone | `(\+?\d[\d\s\-\(\)]{8,15})` | +1-555-123-4567 |
| Name | `^([A-Z][a-z]+ [A-Z][a-z]+)` | John Doe |

## 🔧 AI Configuration

### **AI Environment Variables**
```bash
# AI Database
DATABASE_URL=postgresql://user:password@localhost/resume_db

# AI OCR Settings
TESSERACT_CMD=tesseract

# AI File Upload
MAX_FILE_SIZE=10485760  # 10MB
```

### **AI File Upload Settings**
- **Maximum File Size**: 10MB
- **AI-Supported Formats**: PDF, DOCX, DOC, TXT, RTF, PNG, JPG, JPEG, WEBP
- **AI Upload Directory**: `uploads/` (AI auto-created)

## 🐛 AI Error Handling

### **AI Common Error Responses**
```json
{
  "detail": "AI: File size too large. Maximum size is 10MB"
}
```
```json
{
  "detail": "AI: Invalid file type. Allowed types: .pdf, .docx, .doc, .txt, .rtf, .png, .jpg, .jpeg, .webp"
}
```
```json
{
  "detail": "AI: Error processing resume: No text could be extracted from the file"
}
```

## 🚀 AI Performance Features

- **AI Async Processing**: Non-blocking AI file uploads
- **AI Auto Cleanup**: AI-managed temporary files removal
- **AI Error Recovery**: AI-driven graceful handling of malformed files
- **AI CORS Support**: Cross-origin requests enabled
- **AI Database Integration**: Persistent AI-processed data storage

## 🤝 Contributing to AI Project

1. Fork the AI repository
2. Create a feature branch
3. Make your AI improvements
4. Add AI tests if applicable
5. Submit a pull request

## 📄 License

This AI project is licensed under the MIT License.

## 📞 AI Support

For AI support and questions:
- Create an issue in the AI repository
- Contact the AI development team

---

**🤖 Built with ❤️ using AI: FastAPI, Computer Vision, and NLP** 