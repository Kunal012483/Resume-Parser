import re

import re

def extract_email(text):
    # Normal regex first
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    match = re.search(pattern, text)
    if match:
        return match.group(0)

    # Handle missing '@' due to PDF extraction issues
    # Look for something like 'usernamegmail.com' or 'usernameyahoo.com'
    alt_pattern = r'\b([a-zA-Z0-9._%+-]+)(gmail|yahoo|outlook|hotmail)\.com\b'
    match2 = re.search(alt_pattern, text)
    if match2:
        return match2.group(1) + '@' + match2.group(2) + '.com'

    return None

def extract_phone(text):
    pattern = r'(\+?\d{1,3}[\s\-]?\d{10}|\b\d{10}\b)'
    match = re.search(pattern, text)
    return match.group(0) if match else None
import re
import os

import re

def extract_skills(text):
    """
    Extracts known skills from resume text based on keyword matching.
    """
    found_skills = []
    for skill in SKILLS:
        pattern = r'\b' + re.escape(skill.lower()) + r'\b'
        if re.search(pattern, text.lower()):
            found_skills.append(skill)
    return list(set(found_skills))


SKILLS = [
    'python', 'java', 'c++', 'sql', 'html', 'css', 'javascript',
    'react', 'nodejs', 'django', 'flask', 'machine learning',
    'deep learning', 'data analysis', 'data visualization',
    'tensorflow', 'pytorch', 'nlp', 'opencv', 'git', 'excel',
    'power bi', 'tableau', 'communication', 'leadership',
    'teamwork', 'problem solving'
]
