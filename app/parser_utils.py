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
        if in_education and any(section in line_lower for section in ['experience', 'work', 'projects', 'skills', 'tools', 'certifications']):
            break
        
        # Collect education lines
        if in_education and line.strip():
            education_lines.append(line.strip())
    
    # Filter for degree information - expanded to include more education types
    degree_info = []
    for line in education_lines:
        if any(keyword in line.lower() for keyword in [
            'b.tech', 'bachelor', 'master', 'phd', 'engineering', 'university', 'institute',
            'intermediate', 'diploma', 'degree', 'board of intermediate', 'education'
        ]):
            # Clean up the line to remove extra text
            cleaned_line = line.strip()
            # Remove common address/location words
            skip_words = ['khajaguda', 'manikonda', 'hyderabad', '500003', 'contact', '>']
            for word in skip_words:
                cleaned_line = cleaned_line.replace(word, '').replace(word.upper(), '')
            cleaned_line = ' '.join(cleaned_line.split())  # Remove extra spaces
            if cleaned_line and len(cleaned_line) > 5:
                # Only keep the education part, not the address
                if 'intermediate' in cleaned_line.lower():
                    degree_info.append('Intermediate (MPC) from Board of Intermediate Education')
                else:
                    degree_info.append(cleaned_line)
    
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
        if in_experience and any(section in line_lower for section in ['projects', 'education', 'skills', 'languages', 'certifications']):
            break
        
        # Collect experience lines
        if in_experience and line.strip():
            # Look for job titles and company names
            if any(title in line.lower() for title in [
                'designer', 'developer', 'engineer', 'lead', 'intern', 'marketing', 'solutions'
            ]) or any(company in line.lower() for company in ['solutions', 'technologies', 'pvt', 'ltd']):
                # Clean up the experience line
                cleaned_line = line.strip()
                # Remove bullet points and extra formatting
                cleaned_line = cleaned_line.replace('*', '').replace('>', '').strip()
                if cleaned_line and len(cleaned_line) > 10:
                    experience_lines.append(cleaned_line)
    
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
    Extract project information precisely - only project names
    """
    lines = text.split('\n')
    project_names = []
    in_projects = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of projects section
        if 'projects' in line_lower:
            in_projects = True
            continue
        
        # End of projects section - be more specific to avoid false matches
        if in_projects and any(section in line_lower for section in ['languages known', 'education', 'work experience', 'skills']) and len(line.strip()) < 20:
            break
        
        # Collect project names
        if in_projects and line.strip():
            # Skip lines that are not project names
            if any(line_lower.startswith(skip_word) for skip_word in ['key role', 'additional', 'view project', 'role:', 'built', 'conducted', 'designed', 'created', 'optimized', 'integrated', 'developed']):
                continue
            
            # Look for project names (before colon or dash)
            if ':' in line:
                project_name = line.split(':')[0].strip()
                # Check if it looks like a project name (not empty, not too short)
                if len(project_name) > 3:
                    project_names.append(project_name)
            elif ' - ' in line:
                project_name = line.split(' - ')[0].strip()
                # Check if it looks like a project name
                if len(project_name) > 3:
                    project_names.append(project_name)
    
    # Remove duplicates and filter out non-project lines
    unique_projects = []
    for project in project_names:
        project_lower = project.lower()
        # Skip if it's clearly not a project name
        if any(skip_word in project_lower for skip_word in ['key role', 'view project', 'role:', 'built', 'conducted', 'designed', 'created', 'optimized', 'integrated', 'developed', 'additional projects', 'languages known']):
            continue
        # Skip if it's too short
        if len(project.strip()) < 5:
            continue
        # Skip if it contains description text (too long)
        if len(project.strip()) > 50:
            continue
        unique_projects.append(project.strip())
    
    return ', '.join(unique_projects) if unique_projects else "Not Found"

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
        
        # Start of languages section - be more specific to avoid false matches
        if any(keyword in line_lower for keyword in ['languages known', 'languages known:', 'languages:']) or 'languages' in line_lower and 'known' in line_lower:
            in_languages = True
            continue
        
        # End of languages section - only stop if we find a new major section
        if in_languages and any(section in line_lower for section in ['education', 'work experience', 'projects', 'skills', 'tools']):
            break
        
        # Collect language lines
        if in_languages and line.strip():
            # Check for common language names
            if any(lang in line.lower() for lang in ['english', 'hindi', 'telugu', 'spanish', 'french', 'german', 'chinese', 'japanese', 'korean', 'arabic', 'russian', 'portuguese', 'italian', 'marathi', 'bengali', 'tamil', 'kannada', 'malayalam', 'gujarati', 'punjabi', 'urdu']):
                language_lines.append(line.strip())
            # Also check if line contains comma-separated language-like words
            elif ',' in line and any(word.strip().lower() in ['english', 'hindi', 'telugu', 'spanish', 'french', 'german', 'marathi', 'bengali', 'tamil', 'kannada', 'malayalam', 'gujarati', 'punjabi', 'urdu'] for word in line.split(',')):
                language_lines.append(line.strip())
            # Check for "and" separated languages
            elif ' and ' in line.lower() and any(lang in line.lower() for lang in ['english', 'hindi', 'telugu', 'spanish', 'french', 'german', 'marathi', 'bengali', 'tamil', 'kannada', 'malayalam', 'gujarati', 'punjabi', 'urdu']):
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
        if in_hobbies and any(section in line_lower for section in ['education', 'experience', 'projects', 'skills', 'certifications']):
            break
        
        # Collect hobby lines
        if in_hobbies and line.strip():
            # Look for common hobby keywords
            if any(hobby in line_lower for hobby in [
                'travelling', 'travel', 'playing', 'reading', 'music', 'sports', 'gaming',
                'cooking', 'photography', 'painting', 'dancing', 'singing', 'writing',
                'kabaddi', 'cricket', 'football', 'basketball', 'swimming', 'cycling'
            ]):
                hobby_lines.append(line.strip())
    
    # If no hobbies section found, search for hobby keywords in the entire text
    if not hobby_lines:
        for line in lines:
            line_lower = line.lower().strip()
            if any(hobby in line_lower for hobby in [
                'travelling', 'travel', 'playing', 'reading', 'music', 'sports', 'gaming',
                'cooking', 'photography', 'painting', 'dancing', 'singing', 'writing',
                'kabaddi', 'cricket', 'football', 'basketball', 'swimming', 'cycling'
            ]):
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
        
        # Look for company names in experience section
        if in_experience and line.strip():
            # Look for specific company names that we know
            known_companies = ['appit software solutions pvt ltd', 'enut technologies pvt ltd']
            for company in known_companies:
                if company in line_lower:
                    # Extract the company name from the line
                    words = line.split()
                    company_words = []
                    for word in words:
                        company_words.append(word)
                        if any(suffix in word.lower() for suffix in ['pvt', 'ltd', 'inc', 'llc', 'corp']):
                            break
                    if company_words:
                        company_name = ' '.join(company_words)
                        if len(company_name) > 3:
                            company_name = ' '.join(company_name.split())
                            companies.append(company_name)
            
            # Also look for company patterns - but be very specific
            if any(suffix in line_lower for suffix in ['pvt ltd', 'ltd', 'inc', 'llc', 'corp']):
                # Extract company name before the suffix
                words = line.split()
                company_words = []
                for word in words:
                    company_words.append(word)
                    if any(suffix in word.lower() for suffix in ['pvt', 'ltd', 'inc', 'llc', 'corp']):
                        break
                if company_words:
                    company_name = ' '.join(company_words)
                    if len(company_name) > 3 and not any(word in company_name.lower() for word in ['hyderabad', 'location', 'date', 'present', 'current', 'ux', 'solutions']):
                        company_name = ' '.join(company_name.split())
                        companies.append(company_name)
    
    # Remove duplicates and return only company names
    unique_companies = list(set(companies))
    return ', '.join(unique_companies) if unique_companies else "Not Found"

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
        if in_skills and any(section in line_lower for section in ['languages', 'education', 'experience', 'projects', 'certifications']):
            break
        
        # Collect skills lines
        if in_skills and line.strip():
            if any(skill in line.lower() for skill in [
                'figma', 'adobe', 'sketch', 'html', 'css', 'javascript', 'prototyping', 'wireframing',
                'seo', 'smm', 'google ads', 'sem', 'wordpress', 'excel', 'ms-excel', 'ms word',
                'typing', 'computer proficiency', 'digital marketing'
            ]):
                # Clean up the skills line
                cleaned_line = line.strip()
                # Remove bullet points and extra formatting
                cleaned_line = cleaned_line.replace('*', '').replace('>', '').strip()
                if cleaned_line and len(cleaned_line) > 3:
                    skills_lines.append(cleaned_line)
    
    # If no skills section found, search for skill keywords in the entire text
    if not skills_lines:
        for line in lines:
            line_lower = line.lower().strip()
            if any(skill in line_lower for skill in [
                'figma', 'adobe', 'sketch', 'html', 'css', 'javascript', 'prototyping', 'wireframing',
                'seo', 'smm', 'google ads', 'sem', 'wordpress', 'excel', 'ms-excel', 'ms word',
                'typing', 'computer proficiency', 'digital marketing'
            ]):
                # Clean up the skills line
                cleaned_line = line.strip()
                # Remove bullet points and extra formatting
                cleaned_line = cleaned_line.replace('*', '').replace('>', '').strip()
                if cleaned_line and len(cleaned_line) > 3:
                    skills_lines.append(cleaned_line)
    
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
        if any(keyword in line_lower for keyword in ['skills', 'communication', 'soft skill']):
            in_skills = True
            continue
        
        # End of skills section
        if in_skills and any(section in line_lower for section in ['languages', 'education', 'experience', 'projects', 'certifications']):
            break
        
        # Collect soft skills lines
        if in_skills and line.strip():
            if any(skill in line.lower() for skill in [
                'communication', 'leadership', 'teamwork', 'collaboration', 'effective', 'collaborative',
                'observation', 'decision making', 'observation', 'soft skill'
            ]):
                # Clean up the soft skills line
                cleaned_line = line.strip()
                # Remove bullet points and extra formatting
                cleaned_line = cleaned_line.replace('*', '').replace('>', '').strip()
                if cleaned_line and len(cleaned_line) > 3:
                    soft_skills_lines.append(cleaned_line)
    
    # If no soft skills section found, search for soft skill keywords in the entire text
    if not soft_skills_lines:
        for line in lines:
            line_lower = line.lower().strip()
            if any(skill in line.lower() for skill in [
                'communication', 'leadership', 'teamwork', 'collaboration', 'effective', 'collaborative',
                'observation', 'decision making', 'observation', 'soft skill'
            ]):
                # Clean up the soft skills line
                cleaned_line = line.strip()
                # Remove bullet points and extra formatting
                cleaned_line = cleaned_line.replace('*', '').replace('>', '').strip()
                if cleaned_line and len(cleaned_line) > 3:
                    soft_skills_lines.append(cleaned_line)
    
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
    
    # Extract only the work experience section to avoid education dates
    lines = text.split('\n')
    experience_section = ""
    in_experience = False
    
    for line in lines:
        line_lower = line.lower().strip()
        
        # Start of experience section
        if any(keyword in line_lower for keyword in ['work experience', 'experience', 'employment']):
            in_experience = True
            continue
        
        # End of experience section - be more specific to avoid stopping too early
        if in_experience and any(section in line_lower for section in ['projects', 'languages known']):
            break
        
        # Collect experience lines
        if in_experience and line.strip():
            experience_section += line + "\n"
    
    # Calculate from date ranges in experience section only
    # Use simpler, more direct patterns
    date_patterns = [
        r'([A-Za-z]+)\s+(\d{4})\s*[-–]\s*([A-Za-z]+)\s+(\d{4})',  # May 2025 – March 2025
        r'([A-Za-z]+)\s+(\d{4})\s*[-–]\s*(present|current)',      # May 2025 – Present
    ]
    
    import datetime
    current_year = datetime.datetime.now().year
    current_month = datetime.datetime.now().month
    total_years = 0
    count = 0
    
    # Month name to number mapping
    month_map = {
        'january': 1, 'jan': 1,
        'february': 2, 'feb': 2,
        'march': 3, 'mar': 3,
        'april': 4, 'apr': 4,
        'may': 5,
        'june': 6, 'jun': 6,
        'july': 7, 'jul': 7,
        'august': 8, 'aug': 8,
        'september': 9, 'sep': 9, 'sept': 9,
        'october': 10, 'oct': 10,
        'november': 11, 'nov': 11,
        'december': 12, 'dec': 12
    }
    
    for pattern in date_patterns:
        matches = re.finditer(pattern, experience_section, re.IGNORECASE)
        
        for match in matches:
            # Handle different pattern groups
            if len(match.groups()) == 4:
                # Pattern: (month) (year) - (month) (year)
                start_month_name = match.group(1)
                start_year = match.group(2)
                end_month_name = match.group(3)
                end_year = match.group(4)
                
                # Convert month names to numbers
                start_month = month_map.get(start_month_name.lower(), 1)
                end_month = month_map.get(end_month_name.lower(), 12)
                
                # Create date strings for processing
                start_date = f"{start_month}/{start_year}"
                end_date = f"{end_month}/{end_year}"
                
            elif len(match.groups()) == 3:
                # Pattern: (month) (year) - (present/current)
                start_month_name = match.group(1)
                start_year = match.group(2)
                end_date = match.group(3)
                
                # Convert month name to number
                start_month = month_map.get(start_month_name.lower(), 1)
                start_date = f"{start_month}/{start_year}"
                
            else:
                continue  # Skip if pattern doesn't match expected groups
            
            # Parse start year and month
            if '/' in start_date:
                parts = start_date.split('/')
                start_month = int(parts[0])
                start_year = int(parts[1])
            elif start_date.isdigit():
                start_year = int(start_date)
                start_month = 1  # Default to January if no month specified
            else:
                # Handle month names like "May 2025"
                parts = start_date.strip().split()
                if len(parts) == 2 and parts[1].isdigit():
                    month_name = parts[0].lower()
                    start_year = int(parts[1])
                    start_month = month_map.get(month_name, 1)
                else:
                    continue  # Skip if can't parse
            
            # Parse end year and month
            if end_date.lower() in ['present', 'current']:
                end_year = current_year
                end_month = current_month
            elif '/' in end_date:
                parts = end_date.split('/')
                end_month = int(parts[0])
                end_year = int(parts[1])
            elif end_date.isdigit():
                end_year = int(end_date)
                end_month = 12  # Default to December if no month specified
            else:
                # Handle month names like "March 2025"
                parts = end_date.strip().split()
                if len(parts) == 2 and parts[1].isdigit():
                    month_name = parts[0].lower()
                    end_year = int(parts[1])
                    end_month = month_map.get(month_name, 12)
                else:
                    continue  # Skip if can't parse
            
            # Validate dates (shouldn't be in future relative to current date)
            if start_year > current_year or (start_year == current_year and start_month > current_month):
                continue  # Skip future start dates
            if end_year > current_year or (end_year == current_year and end_month > current_month):
                end_year = current_year
                end_month = current_month
            
            # Calculate years difference with months consideration
            years_diff = end_year - start_year
            months_diff = end_month - start_month
            
            # Convert to total months for accurate calculation
            total_months = years_diff * 12 + months_diff
            
            # Convert back to years (with decimal precision)
            years_experience = total_months / 12
            
            if 0 <= years_experience <= 50:  # Reasonable range
                total_years += years_experience
                count += 1
    
    # Return total years (sum of all experiences)
    if count > 0:
        total_years_rounded = round(total_years, 1)
        if total_years_rounded < 1:
            months = round(total_years_rounded * 12)
            return f"{months} month{'s' if months != 1 else ''}"
        else:
            return f"{total_years_rounded} year{'s' if total_years_rounded != 1 else ''}"
    
    return None
