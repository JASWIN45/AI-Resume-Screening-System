import os
from PyPDF2 import PdfReader

# Skills required for the job
required_skills = [
    "python",
    "data science",
    "machine learning",
    "sql",
    "communication",
    "problem solving"
]

# Function to extract text from PDF resume
def extract_text_from_pdf(pdf_path):

    text = ""

    try:
        reader = PdfReader(pdf_path)

        for page in reader.pages:

            extracted_text = page.extract_text()

            if extracted_text:
                text += extracted_text

    except Exception as error:
        print("Error reading file:", error)

    return text.lower()


# Function to calculate resume score
def calculate_score(resume_text, skills):

    score = 0
    matched_skills = []

    for skill in skills:

        if skill.lower() in resume_text:

            score += 1
            matched_skills.append(skill)

    return score, matched_skills


# Folder containing resumes
resume_folder = "resumes"

results = []


# Read all resumes from folder
for file in os.listdir(resume_folder):

    if file.endswith(".pdf"):

        file_path = os.path.join(resume_folder, file)

        print(f"\nChecking Resume: {file}")

        # Extract text from resume
        resume_text = extract_text_from_pdf(file_path)

        # Calculate score
        score, matched_skills = calculate_score(
            resume_text,
            required_skills
        )

        # Store result
        results.append({
            "Candidate": file,
            "Score": score,
            "Matched Skills": matched_skills
        })


# Sort candidates based on score
ranked_candidates = sorted(
    results,
    key=lambda candidate: candidate["Score"],
    reverse=True
)


# Display results
print("\nResume Screening Results\n")

for rank, candidate in enumerate(ranked_candidates, start=1):

    print(f"Rank #{rank}")
    print("Candidate :", candidate["Candidate"])
    print("Score     :", candidate["Score"])
    print("Skills    :", ", ".join(candidate["Matched Skills"]))
    print("-" * 30)