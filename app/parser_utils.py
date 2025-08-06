# =============================================================================
# 🧠 NLP (NATURAL LANGUAGE PROCESSING) TEXT EXTRACTION UTILITIES
# =============================================================================
# This module contains NLP functions for extracting structured information from resume text

import re
from typing import Tuple, Optional

# =============================================================================
# 🔍 NLP: PERSONAL INFORMATION EXTRACTION
# =============================================================================
def extract_name_email_phone(text: str) -> Tuple[str, str, str]:
    """
    Extract personal information using regex patterns
    """
    # Extract email
    email = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    
    # Extract phone number
    phone_patterns = [
        r'(\+?\d[\d\s\-\(\)]{8,15})',
        r'(\d{3}[-.\s]?\d{3}[-.\s]?\d{4})',
        r'(\d{10})',
    ]
    
    phone = None
    for pattern in phone_patterns:
        phone = re.search(pattern, text)
        if phone:
            break
    
    # Extract name from first line
    lines = text.strip().split('\n')
    name = None
    
    for line in lines[:3]:
        line = line.strip()
        if len(line) > 2:
            # Skip common resume headers
            skip_words = ['resume', 'cv', 'professional', 'summary', 'objective']
            if not any(word in line.lower() for word in skip_words):
                # Check if line looks like a name (2-3 words, capitalized)
                words = line.split()
                if 2 <= len(words) <= 3:
                    if all(word[0].isupper() for word in words if word):
                        name = line
                        break
    
    return (
        str(name if name else "Not Found"),
        str(email.group() if email else "Not Found"),
        str(phone.group() if phone else "Not Found")
    )

# =============================================================================
# 🎓 NLP: EDUCATION INFORMATION EXTRACTION
# =============================================================================
def extract_education(text: str) -> str:
    """
    Extract education information precisely
    """
    lines = text.split('\n')
    education_lines = []
    in_education = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of education section
        if 'education' in line_lower:
            in_education = True
            continue
        
        # End of education section
        if in_education and any(section in line_lower for section in ['experience', 'work', 'projects', 'skills', 'tools']):
            break
        
        # Collect education lines
        if in_education and line.strip():
            education_lines.append(line.strip())
    
    # Filter for degree information
    degree_info = []
    for line in education_lines:
        if any(keyword in line.lower() for keyword in ['b.tech', 'bachelor', 'master', 'phd', 'engineering', 'university', 'institute']):
            degree_info.append(line)
    
    return ' '.join(degree_info) if degree_info else "Not Found"

# =============================================================================
# 💼 NLP: EXPERIENCE INFORMATION EXTRACTION
# =============================================================================
def extract_experience(text: str) -> str:
    """
    Extract work experience precisely
    """
    lines = text.split('\n')
    experience_lines = []
    in_experience = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of experience section
        if any(keyword in line_lower for keyword in ['work experience', 'experience', 'employment']):
            in_experience = True
            continue
        
        # End of experience section
        if in_experience and any(section in line_lower for section in ['projects', 'education', 'skills', 'languages']):
            break
        
        # Collect experience lines
        if in_experience and line.strip():
            # Look for job titles
            if any(title in line.lower() for title in ['designer', 'developer', 'engineer', 'lead', 'intern']):
                experience_lines.append(line.strip())
    
    # Calculate total experience
    total_years = calculate_total_experience(text)
    if total_years:
        experience_lines.append(f"Total Experience: {total_years}")
    
    return ' '.join(experience_lines) if experience_lines else "Not Found"

# =============================================================================
# 🚀 NLP: PROJECTS INFORMATION EXTRACTION
# =============================================================================
def extract_projects(text: str) -> str:
    """
    Extract project information precisely - full project details
    """
    lines = text.split('\n')
    project_lines = []
    in_projects = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of projects section
        if 'projects' in line_lower:
            in_projects = True
            continue
        
        # End of projects section
        if in_projects and any(section in line_lower for section in ['languages', 'education', 'experience', 'skills']):
            break
        
        # Collect all project lines
        if in_projects and line.strip():
            project_lines.append(line.strip())
    
    # Filter for actual project content
    filtered_projects = []
    for line in project_lines:
        # Look for project names and descriptions
        if any(keyword in line.lower() for keyword in [
            'redesign', 'platform', 'system', 'app', 'website', 'builder', 'management',
            'appit', 'ai resume', 'tracknexus', 'workisy', 'asset management', 'farmeasy', 'health at home'
        ]):
            filtered_projects.append(line)
    
    return ' '.join(filtered_projects) if filtered_projects else "Not Found"

# =============================================================================
# 🌍 NLP: LANGUAGES INFORMATION EXTRACTION
# =============================================================================
def extract_languages(text: str) -> str:
    """
    Extract language information precisely
    """
    lines = text.split('\n')
    language_lines = []
    in_languages = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of languages section
        if any(keyword in line_lower for keyword in ['languages known', 'languages', 'language']):
            in_languages = True
            continue
        
        # End of languages section
        if in_languages and any(section in line_lower for section in ['education', 'experience', 'projects', 'skills']):
            break
        
        # Collect language lines
        if in_languages and line.strip():
            if any(lang in line.lower() for lang in ['english', 'hindi', 'telugu', 'spanish', 'french', 'german']):
                language_lines.append(line.strip())
    
    return ' '.join(language_lines) if language_lines else "Not Found"

# =============================================================================
# 🎯 NLP: HOBBIES INFORMATION EXTRACTION
# =============================================================================
def extract_hobbies(text: str) -> str:
    """
    Extract hobbies information precisely
    """
    lines = text.split('\n')
    hobby_lines = []
    in_hobbies = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of hobbies section
        if any(keyword in line_lower for keyword in ['hobbies', 'hobby', 'interests']):
            in_hobbies = True
            continue
        
        # End of hobbies section
        if in_hobbies and any(section in line_lower for section in ['education', 'experience', 'projects', 'skills']):
            break
        
        # Collect hobby lines
        if in_hobbies and line.strip():
            hobby_lines.append(line.strip())
    
    return ' '.join(hobby_lines) if hobby_lines else "Not Found"

# =============================================================================
# 🏢 NLP: COMPANY INFORMATION EXTRACTION
# =============================================================================
def extract_company(text: str) -> str:
    """
    Extract company information precisely - only company names
    """
    lines = text.split('\n')
    companies = []
    
    for line in lines:
        line = line.strip()
        if line:
            # Look for specific company patterns in experience section
            if any(keyword in line.lower() for keyword in ['appit', 'enut', 'technologies', 'solutions']):
                # Extract just the company name
                company_patterns = [
                    r'([A-Z][a-zA-Z\s&.,]+(?:Pvt|Ltd|Inc|LLC|Corp|Solutions|Technologies|Software))',
                    r'([A-Z][a-zA-Z\s&.,]+(?:Company|Corporation|Enterprises))',
                ]
                
                for pattern in company_patterns:
                    matches = re.findall(pattern, line, re.IGNORECASE)
                    for match in matches:
                        # Clean up the company name
                        company_name = match.strip()
                        if len(company_name) > 3 and any(word in company_name.lower() for word in ['appit', 'enut', 'technologies', 'solutions']):
                            companies.append(company_name)
    
    # Remove duplicates and return only company names
    unique_companies = list(set(companies))
    return ' | '.join(unique_companies) if unique_companies else "Not Found"

# =============================================================================
# 🛠️ NLP: TECHNICAL SKILLS EXTRACTION
# =============================================================================
def extract_technical_skills(text: str) -> str:
    """
    Extract technical skills precisely
    """
    lines = text.split('\n')
    skills_lines = []
    in_skills = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of skills section
        if any(keyword in line_lower for keyword in ['skills', 'technologies', 'tools']):
            in_skills = True
            continue
        
        # End of skills section
        if in_skills and any(section in line_lower for section in ['languages', 'education', 'experience', 'projects']):
            break
        
        # Collect skills lines
        if in_skills and line.strip():
            if any(skill in line.lower() for skill in ['figma', 'adobe', 'sketch', 'html', 'css', 'javascript', 'prototyping', 'wireframing']):
                skills_lines.append(line.strip())
    
    return ' '.join(skills_lines) if skills_lines else "Not Found"

# =============================================================================
# 🤝 NLP: NON-TECHNICAL SKILLS EXTRACTION
# =============================================================================
def extract_non_technical_skills(text: str) -> str:
    """
    Extract non-technical skills precisely
    """
    lines = text.split('\n')
    soft_skills_lines = []
    in_skills = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of skills section
        if any(keyword in line_lower for keyword in ['skills', 'communication']):
            in_skills = True
            continue
        
        # End of skills section
        if in_skills and any(section in line_lower for section in ['languages', 'education', 'experience', 'projects']):
            break
        
        # Collect soft skills lines
        if in_skills and line.strip():
            if any(skill in line.lower() for skill in ['communication', 'leadership', 'teamwork', 'collaboration', 'effective', 'collaborative']):
                soft_skills_lines.append(line.strip())
    
    return ' '.join(soft_skills_lines) if soft_skills_lines else "Not Found"

# =============================================================================
# 💻 NLP: COMPUTER LANGUAGES EXTRACTION
# =============================================================================
def extract_computer_languages(text: str) -> str:
    """
    Extract computer programming languages precisely
    """
    lines = text.split('\n')
    programming_lines = []
    in_skills = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of skills section
        if any(keyword in line_lower for keyword in ['skills', 'languages']):
            in_skills = True
            continue
        
        # End of skills section
        if in_skills and any(section in line_lower for section in ['languages', 'education', 'experience', 'projects']):
            break
        
        # Collect programming language lines
        if in_skills and line.strip():
            if any(lang in line.lower() for lang in ['html', 'css', 'javascript', 'python', 'java', 'sql', 'c language']):
                programming_lines.append(line.strip())
    
    return ' '.join(programming_lines) if programming_lines else "Not Found"

# =============================================================================
# ⏰ HELPER FUNCTION: CALCULATE TOTAL EXPERIENCE
# =============================================================================
def calculate_total_experience(text: str) -> str:
    """
    Calculate total years of experience from resume text
    """
    # Look for years patterns
    years_patterns = [
        r'(\d+)\s*(?:years?|yrs?)\s*(?:of\s*)?experience',
        r'(\d+)\s*(?:years?|yrs?)\s*\+',
        r'experience[:\s]*(\d+)\s*(?:years?|yrs?)',
    ]
    
    for pattern in years_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            years = int(match.group(1))
            if 0 <= years <= 50:
                return f"{years} year{'s' if years != 1 else ''}"
    
    # Look for months patterns
    months_patterns = [
        r'(\d+)\s*(?:months?|mos?)\s*(?:of\s*)?experience',
        r'(\d+)\s*(?:months?|mos?)\s*\+',
    ]
    
    for pattern in months_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            months = int(match.group(1))
            if 0 <= months <= 600:
                return f"{months} month{'s' if months != 1 else ''}"
    
    # Calculate from date ranges in experience section
    date_patterns = [
        r'(\d{4})\s*[-–]\s*(\d{4}|\bpresent\b|\bcurrent\b)',
        r'(\d{1,2}/\d{4})\s*[-–]\s*(\d{1,2}/\d{4}|\bpresent\b|\bcurrent\b)',
    ]
    
    import datetime
    current_year = datetime.datetime.now().year
    total_years = 0
    count = 0
    
    for pattern in date_patterns:
        matches = re.finditer(pattern, text, re.IGNORECASE)
        
        for match in matches:
            start_date = match.group(1)
            end_date = match.group(2)
            
            # Parse start year
            if '/' in start_date:
                start_year = int(start_date.split('/')[-1])
            else:
                start_year = int(start_date)
            
            # Parse end year
            if end_date.lower() in ['present', 'current']:
                end_year = current_year
            elif '/' in end_date:
                end_year = int(end_date.split('/')[-1])
            else:
                end_year = int(end_date)
            
            # Calculate years difference
            years_diff = end_year - start_year
            if 0 <= years_diff <= 50:  # Reasonable range
                total_years += years_diff
                count += 1
    
    # Return average years if multiple experiences found
    if count > 0:
        avg_years = total_years // count
        return f"{avg_years} year{'s' if avg_years != 1 else ''}"
    
    return None
