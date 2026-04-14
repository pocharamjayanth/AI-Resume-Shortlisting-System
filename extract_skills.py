import spacy

# 1. Load the AI Brain
nlp = spacy.load("en_core_web_sm")

# 2. Define the skills we are looking for
required_skills = ["python", "sql", "machine learning", "project management", "marketing", "sales"]

def extract_skills(text):
    doc = nlp(text.lower()) 
    found_skills = []
    for skill in required_skills:
        if skill in doc.text:
            found_skills.append(skill.capitalize())
    return found_skills

# 3. This section is what Python looks for (The __main__ module)
if __name__ == "__main__":
    test_text = "I am a Software Engineer skilled in Python and SQL."
    skills = extract_skills(test_text)
    print("✅ AI Brain is working!")
    print(f"✅ AI found these skills: {skills}")