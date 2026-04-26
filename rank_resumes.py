import os
import fitz  # PyMuPDF
import spacy
import pandas as pd

# 1. Setup AI and Paths
nlp = spacy.load("en_core_web_sm")
resume_folder = "resumes"
jd_path = "job_description/jd.txt"

# 2. Skills we are looking for
required_skills = ["python", "sql", "machine learning", "project management", "marketing", "sales"]

def get_score(resume_text):
    found_skills = []
    for skill in required_skills:
        if skill in resume_text.lower():
            found_skills.append(skill.capitalize())
    # Score is simply the number of matching skills
    return found_skills, len(found_skills)

# 3. Process all resumes
results = []
for filename in os.listdir(resume_folder):
    if filename.endswith(".pdf"):
        doc = fitz.open(os.path.join(resume_folder, filename))
        text = ""
        for page in doc:
            text += page.get_text()
        
        matched_skills, score = get_score(text)
        results.append({
            "Candidate": filename,
            "Skills Found": ", ".join(matched_skills),
            "Score": score
        })

# 4. Rank and Display
df = pd.DataFrame(results)
df = df.sort_values(by="Score", ascending=False) # Rank highest to lowest

print("\n--- AI RESUME RANKING REPORT ---")
print(df.to_string(index=False))

# 5. Save to Excel/CSV
df.to_csv("Ranked_Candidates.csv", index=False)
print("\n[SUCCESS] Report saved as Ranked_Candidates.csv")