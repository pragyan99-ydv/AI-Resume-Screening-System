from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def analyze_resume(resume_text, job_description, github_data=None):

    github_prompt = ""

    if github_data:

        projects = ""

        for repo in github_data["projects"][:5]:

            projects += f"""
Project: {repo['name']}
Language: {repo['language']}
Stars: {repo['stars']}
Description: {repo['description']}
Repository: {repo['url']}

"""

        github_prompt = f"""

=========================
GITHUB PROFILE
=========================

Name:
{github_data['name']}

Username:
{github_data['username']}

Bio:
{github_data['bio']}

Repositories:
{github_data['public_repos']}

Followers:
{github_data['followers']}

Following:
{github_data['following']}

Stars:
{github_data['stars']}

Languages:
{github_data['languages']}

Top Projects:

{projects}

"""

    prompt = f"""
You are an Expert ATS Recruiter, HR Manager, Technical Interviewer and GitHub Reviewer.

Analyze the candidate using:

1. Resume
2. Job Description
3. GitHub Profile (if available)

{github_prompt}

=========================
RESUME
=========================

{resume_text}

=========================
JOB DESCRIPTION
=========================

{job_description}

Return your answer in professional markdown.

# 📊 Resume Score
Give score out of 100.

# 🎯 ATS Match
Give ATS Match percentage.

# 🐙 GitHub Score
Give GitHub score out of 100.

# ✅ Matching Skills

# ❌ Missing Skills

# 💪 Strengths

# ⚠ Weaknesses

# 🚀 Best GitHub Projects
Recommend the best GitHub projects to showcase.

# 📚 Skills To Learn

# 💼 Recommended Job Roles

# 📝 Resume Improvements

# ⭐ GitHub Improvements

# 🎯 Final Hiring Recommendation
Explain whether the candidate is Ready, Good, or Needs Improvement.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.3

    )

    return response.choices[0].message.content


def chat_with_resume(resume_text, question):

    prompt = f"""
You are an AI Resume Career Assistant.

Answer the user's question based only on the resume.

Resume:

{resume_text}

Question:

{question}

Give a professional answer.
"""

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],

        temperature=0.4

    )

    return response.choices[0].message.content