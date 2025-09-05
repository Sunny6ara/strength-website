from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

FILE_NAME = "strengths.csv"

# --- Helper: Extract strengths ---
def extract_strengths(data):
    keywords = {
        "hardworking": ["hardworking", "dedicated", "diligent", "consistent"],
        "communication": ["communication", "speaking", "public", "presentation"],
        "problem solving": ["problem", "solution", "analytical", "critical"],
        "leadership": ["leader", "guiding", "motivating", "managing"],
        "teamwork": ["team", "collaboration", "cooperation"],
        "creativity": ["creative", "idea", "innovation", "design"],
        "patience": ["calm", "patience", "tolerant"],
    }

    found = []
    text = " ".join(data).lower()

    for strength, words in keywords.items():
        if any(w in text for w in words):
            found.append(strength.capitalize())

    return list(set(found)) if found else ["Unique Personality"]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name")
        q1 = request.form.get("q1")
        q2 = request.form.get("q2")
        q3 = request.form.get("q3")
        q4 = request.form.get("q4")
        q5 = request.form.get("q5")
        q6 = request.form.get("q6")
        q7 = request.form.get("q7")

        answers = [q1, q2, q3, q4, q5, q6, q7]
        strengths = extract_strengths(answers)

        # Save to CSV
        new_row = pd.DataFrame([[name] + answers + [", ".join(strengths)]],
                               columns=["Name", "Talent", "Best Situations", "Qualities",
                                        "Problem Example", "3 Words", "Career Role",
                                        "Trusted Responsibility", "Strengths"])
        
        if os.path.exists(FILE_NAME):
            new_row.to_csv(FILE_NAME, mode="a", header=False, index=False)
        else:
            new_row.to_csv(FILE_NAME, mode="w", header=True, index=False)

        return render_template("result.html", name=name, strengths=strengths)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
