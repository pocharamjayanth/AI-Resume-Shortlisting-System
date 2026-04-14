import fitz  # PyMuPDF
import os

# 1. Path to your folders
resume_folder = "resumes"

def get_text_from_pdfs(folder_path):
    all_resume_data = {}
    
    # Loop through every file in the folder
    for filename in os.listdir(folder_path):
        if filename.endswith(".pdf"):
            file_path = os.path.join(folder_path, filename)
            
            # Open the PDF
            doc = fitz.open(file_path)
            text = ""
            for page in doc:
                text += page.get_text()
            
            # Store the text using the filename as the key
            all_resume_data[filename] = text
            print(f"✅ Successfully parsed: {filename}")
            
    return all_resume_data

# Run the parser
resumes = get_text_from_pdfs(resume_folder)
print(f"\nTotal resumes parsed: {len(resumes)}")