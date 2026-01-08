import os
from dotenv import load_dotenv
import google.generativeai as genai
from pypdf import PdfReader

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

print("AI Resume Screening System 🤖")
print("------------------------------")

#--------------function to read pdf-----------------
def read_pdf(file_path):
    text = ""
    reader = PdfReader(file_path)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

# Take inputs
resume_path = input("\nPaste the RESUME path:\n")
job_desc = input("\nPaste the JOB DESCRIPTION:\n")

#read resume from pdf
resume_text = read_pdf(resume_path)

if not resume_text.strip():
    print("\nCould not read text from the pdf.")
    print("try using a text based pdf and not scanned images.")
    exit()

# Prompt for AI
prompt = f"""
You are a recruitment assistant.

Analyze the following resume and job description.

1. Extract key skills from the resume.
2. Compare them with the job requirements.
3. Give a match score out of 100.
4. List missing skills.
5. Give a short hiring recommendation.

Resume:
{resume_text}

Job Description:
{job_desc}

Return the answer in this format:

Match Score: <number>/100
Key Skills: <comma separated>
Missing Skills: <comma separated>
Recommendation: <1 line>
"""

# Use working Gemini model
model = genai.GenerativeModel("models/gemini-2.5-flash")
response = model.generate_content(prompt)

print("\n--- AI Analysis Result ---\n")
print(response.text)