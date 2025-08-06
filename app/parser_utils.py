# =============================================================================
# 🧠 NLP (NATURAL LANGUAGE PROCESSING) TEXT EXTRACTION UTILITIES
# =============================================================================
# This module contains NLP functions for extracting structured information from resume text
# NLP Techniques Used:
# - Regular Expressions (Regex) for pattern matching
# - Keyword-based text analysis
# - Text segmentation and parsing
# - Pattern recognition algorithms

import re

# =============================================================================
# 🔍 NLP: PERSONAL INFORMATION EXTRACTION
# =============================================================================
def extract_name_email_phone(text):
    """
    NLP Function: Extract personal information using regex patterns
    
    NLP Techniques Used:
    - Regular Expressions for pattern matching
    - Text analysis for name identification
    - Pattern recognition for contact information
    """
    # =============================================================================
    # 📧 NLP: EMAIL EXTRACTION USING REGEX
    # =============================================================================
    # NLP: Use regex pattern to find email addresses in text
    # Pattern: [\w\.-]+@[\w\.-]+\.\w+
    # This regex matches standard email format: username@domain.com
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    
    # =============================================================================
    # 📞 NLP: PHONE NUMBER EXTRACTION USING REGEX
    # =============================================================================
    # NLP: Multiple regex patterns for different phone number formats
    # This handles international, US, and simple phone number formats
    phone_patterns = [
        r'(\+?\d[\d\s\-\(\)]{8,15})',  # International format: +1-555-123-4567
        r'(\d{3}[-.\s]?\d{3}[-.\s]?\d{4})',  # US format: 555-123-4567
        r'(\d{10})',  # Simple 10 digits: 5551234567
    ]
    
    phone = None
    for pattern in phone_patterns:
        phone = re.search(pattern, text)
        if phone:
            break
    
    # =============================================================================
    # 👤 NLP: NAME EXTRACTION USING TEXT ANALYSIS
    # =============================================================================
    # NLP: Advanced text analysis to identify names
    # Uses multiple strategies: line analysis, pattern matching, capitalization rules
    lines = text.strip().split('\n')
    name = None
    
    # NLP: Analyze first few lines for name patterns
    for i, line in enumerate(lines[:5]):
        line = line.strip()
        if len(line) > 2:
            # NLP: Skip common resume headers using keyword filtering
            skip_words = ['resume', 'cv', 'professional', 'summary', 'objective', 'experience', 'education']
            if not any(word in line.lower() for word in skip_words):
                # NLP: Check if line looks like a name (2-3 words, capitalized)
                words = line.split()
                if 2 <= len(words) <= 3:
                    if all(word[0].isupper() for word in words if word):
                        name = line
                        break
    
    # NLP: If still no name, try regex patterns for name extraction
    if not name:
        name_patterns = [
            r'^([A-Z][a-z]+ [A-Z][a-z]+)',  # First Last format
            r'^([A-Z][a-z]+ [A-Z][a-z]+ [A-Z][a-z]+)',  # First Middle Last format
            r'Name[:\s]*([A-Z][a-z]+ [A-Z][a-z]+)',  # Name: First Last format
        ]
        
        for pattern in name_patterns:
            name_match = re.search(pattern, text, re.MULTILINE)
            if name_match:
                name = name_match.group(1)
                break
    
    return (
        str(name if name else "Unknown"),
        str(email.group() if email else "Not Found"),
        str(phone.group() if phone else "Not Found")
    )

# =============================================================================
# 🎓 NLP: EDUCATION INFORMATION EXTRACTION
# =============================================================================
def extract_education(text):
    """
    NLP Function: Extract education information using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context-aware text extraction
    - Section identification
    """
    # NLP: Define education-related keywords for text analysis
    education_keywords = ['education', 'degree', 'bachelor', 'master', 'phd', 'university', 'college', 'school']
    lines = text.lower().split('\n')
    education_lines = []
    
    # NLP: Scan text for education keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in education_keywords):
            # NLP: Extract next few lines as education details (context analysis)
            for j in range(i, min(i+5, len(lines))):
                if lines[j].strip():
                    education_lines.append(lines[j])
    
    return ' '.join(education_lines) if education_lines else "Not Found"

# =============================================================================
# 💼 NLP: EXPERIENCE INFORMATION EXTRACTION
# =============================================================================
def extract_experience(text):
    """
    NLP Function: Extract work experience using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context extraction
    - Section identification
    """
    # NLP: Define experience-related keywords for text analysis
    experience_keywords = ['experience', 'work', 'employment', 'job', 'position', 'role']
    lines = text.lower().split('\n')
    experience_lines = []
    
    # NLP: Scan text for experience keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in experience_keywords):
            # NLP: Extract next few lines as experience details (context analysis)
            for j in range(i, min(i+8, len(lines))):
                if lines[j].strip():
                    experience_lines.append(lines[j])
    
    return ' '.join(experience_lines) if experience_lines else "Not Found"

# =============================================================================
# 🚀 NLP: PROJECTS INFORMATION EXTRACTION
# =============================================================================
def extract_projects(text):
    """
    NLP Function: Extract project information using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context extraction
    - Section identification
    """
    # NLP: Define project-related keywords for text analysis
    project_keywords = ['projects', 'project', 'portfolio', 'achievements']
    lines = text.lower().split('\n')
    project_lines = []
    
    # NLP: Scan text for project keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in project_keywords):
            # NLP: Extract next few lines as project details (context analysis)
            for j in range(i, min(i+6, len(lines))):
                if lines[j].strip():
                    project_lines.append(lines[j])
    
    return ' '.join(project_lines) if project_lines else "Not Found"

# =============================================================================
# 🌍 NLP: LANGUAGES INFORMATION EXTRACTION
# =============================================================================
def extract_languages(text):
    """
    NLP Function: Extract language information using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context extraction
    - Language pattern recognition
    """
    # NLP: Define language-related keywords for text analysis
    language_keywords = ['languages', 'language', 'speak', 'fluent', 'native', 'intermediate', 'basic']
    lines = text.lower().split('\n')
    language_lines = []
    
    # NLP: Scan text for language keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in language_keywords):
            # NLP: Extract next few lines as language details (context analysis)
            for j in range(i, min(i+4, len(lines))):
                if lines[j].strip():
                    language_lines.append(lines[j])
    
    return ' '.join(language_lines) if language_lines else "Not Found"

# =============================================================================
# 🎯 NLP: HOBBIES INFORMATION EXTRACTION
# =============================================================================
def extract_hobbies(text):
    """
    NLP Function: Extract hobbies information using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context extraction
    - Section identification
    """
    # NLP: Define hobbies-related keywords for text analysis
    hobby_keywords = ['hobbies', 'hobby', 'interests', 'activities', 'leisure']
    lines = text.lower().split('\n')
    hobby_lines = []
    
    # NLP: Scan text for hobby keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in hobby_keywords):
            # NLP: Extract next few lines as hobby details (context analysis)
            for j in range(i, min(i+4, len(lines))):
                if lines[j].strip():
                    hobby_lines.append(lines[j])
    
    return ' '.join(hobby_lines) if hobby_lines else "Not Found"

# =============================================================================
# 🏢 NLP: COMPANY INFORMATION EXTRACTION
# =============================================================================
def extract_company(text):
    """
    NLP Function: Extract company information using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Context extraction
    - Company name pattern recognition
    """
    # NLP: Define company-related keywords for text analysis
    company_keywords = ['company', 'corporation', 'inc', 'ltd', 'llc', 'enterprises']
    lines = text.lower().split('\n')
    company_lines = []
    
    # NLP: Scan text for company keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in company_keywords):
            # NLP: Extract next few lines as company details (context analysis)
            for j in range(i, min(i+3, len(lines))):
                if lines[j].strip():
                    company_lines.append(lines[j])
    
    return ' '.join(company_lines) if company_lines else "Not Found"

# =============================================================================
# 🛠️ NLP: TECHNICAL SKILLS EXTRACTION
# =============================================================================
def extract_technical_skills(text):
    """
    NLP Function: Extract technical skills using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Skills pattern recognition
    - Technical terminology identification
    """
    # NLP: Define technical skills-related keywords for text analysis
    skills_keywords = ['technical skills', 'skills', 'technologies', 'tools', 'programming', 'software']
    lines = text.lower().split('\n')
    skills_lines = []
    
    # NLP: Scan text for skills keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in skills_keywords):
            # NLP: Extract next few lines as skills details (context analysis)
            for j in range(i, min(i+6, len(lines))):
                if lines[j].strip():
                    skills_lines.append(lines[j])
    
    return ' '.join(skills_lines) if skills_lines else "Not Found"

# =============================================================================
# 🤝 NLP: NON-TECHNICAL SKILLS EXTRACTION
# =============================================================================
def extract_non_technical_skills(text):
    """
    NLP Function: Extract non-technical skills using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Soft skills pattern recognition
    - Context extraction
    """
    # NLP: Define non-technical skills-related keywords for text analysis
    soft_skills_keywords = ['soft skills', 'communication', 'leadership', 'teamwork', 'problem solving']
    lines = text.lower().split('\n')
    soft_skills_lines = []
    
    # NLP: Scan text for soft skills keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in soft_skills_keywords):
            # NLP: Extract next few lines as soft skills details (context analysis)
            for j in range(i, min(i+4, len(lines))):
                if lines[j].strip():
                    soft_skills_lines.append(lines[j])
    
    return ' '.join(soft_skills_lines) if soft_skills_lines else "Not Found"

# =============================================================================
# 💻 NLP: COMPUTER LANGUAGES EXTRACTION
# =============================================================================
def extract_computer_languages(text):
    """
    NLP Function: Extract computer programming languages using keyword analysis
    
    NLP Techniques Used:
    - Keyword-based text analysis
    - Programming language pattern recognition
    - Technical terminology identification
    """
    # NLP: Define programming language keywords for text analysis
    programming_keywords = ['programming languages', 'languages', 'python', 'java', 'javascript', 'sql']
    lines = text.lower().split('\n')
    programming_lines = []
    
    # NLP: Scan text for programming language keywords and extract surrounding context
    for i, line in enumerate(lines):
        if any(keyword in line for keyword in programming_keywords):
            # NLP: Extract next few lines as programming language details (context analysis)
            for j in range(i, min(i+5, len(lines))):
                if lines[j].strip():
                    programming_lines.append(lines[j])
    
    return ' '.join(programming_lines) if programming_lines else "Not Found"
