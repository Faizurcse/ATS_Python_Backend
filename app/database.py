import psycopg2
from urllib.parse import urlparse, parse_qs
from dotenv import load_dotenv
import os

# 🔄 Load environment variables from .env
load_dotenv()

# 📥 Get DATABASE_URL from .env
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise Exception("❌ DATABASE_URL not found in .env file")

# 🔍 Parse the URL
url = urlparse(DATABASE_URL)
query_params = parse_qs(url.query)

DB_NAME = url.path[1:]  # removes leading /
DB_USER = url.username
DB_PASS = url.password
DB_HOST = url.hostname
DB_PORT = url.port
DB_SSLMODE = query_params.get("sslmode", ["disable"])[0]

def init_db():
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT,
        sslmode=DB_SSLMODE
    )
    cur = conn.cursor()

    # Drop existing table to update schema
    cur.execute('DROP TABLE IF EXISTS resumes_parsed')
    
    cur.execute('''
        CREATE TABLE IF NOT EXISTS resumes_parsed (
            id SERIAL PRIMARY KEY,
            name TEXT,
            email TEXT,
            phone TEXT,
            projects TEXT,
            education TEXT,
            languages TEXT,
            hobbies TEXT,
            experience TEXT,
            company TEXT,
            resume_text TEXT,
            filename TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            technical_skills TEXT,
            non_technical_skills TEXT,
            computer_languages TEXT
        )
    ''')

    conn.commit()
    cur.close()
    conn.close()
    print("✅ Table 'resumes_parsed' is ready.")

def insert_resume_data(name, email, phone, projects, education, languages, hobbies, experience, company, resume_text, technical_skills, non_technical_skills, computer_languages, filename):
    conn = psycopg2.connect(
        dbname=DB_NAME,
        user=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT,
        sslmode=DB_SSLMODE
    )
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO resumes_parsed (name, email, phone, projects, education, languages, hobbies, experience, company, resume_text, technical_skills, non_technical_skills, computer_languages, filename) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
        (name, email, phone, projects, education, languages, hobbies, experience, company, resume_text, technical_skills, non_technical_skills, computer_languages, filename)
    )
    conn.commit()
    cur.close()
    conn.close()
    print(f"✅ Inserted: {name}, {email}, {phone}, {filename}")

# Call at import
init_db()
