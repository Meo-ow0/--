import os
import json
from flask import Flask, render_template, request
from google import genai
from google.genai import types
from pypdf import PdfReader

app = Flask(__name__)
client = genai.Client()

@app.route("/", methods=["GET", "POST"])
def index():
    exam_data = None
    error = None

    if request.method == "POST":
        school_name = request.form.get("school_name", "Sunrise Public School")
        subject = request.form.get("subject", "Science")
        grade = request.form.get("grade", "Class 10")
        difficulty = request.form.get("difficulty", "Medium")
        topic_text = request.form.get("topic_text", "")
        
        # Check if teacher uploaded a PDF chapter
        pdf_file = request.files.get("pdf_file")
        if pdf_file and pdf_file.filename != "":
            reader = PdfReader(pdf_file)
            extracted = ""
            for page in reader.pages[:5]:  # Read first 5 pages for speed
                extracted += page.extract_text() or ""
            topic_text = extracted[:12000]  # Keep within safe token limit

        if not topic_text.strip():
            error = "Please enter a topic/notes or upload a chapter PDF."
        else:
            prompt = f"""
            You are an expert school teacher. Create a structured question paper based on the following syllabus content.
            Subject: {subject}, Grade: {grade}, Difficulty: {difficulty}.
            Generate 5 Multiple Choice Questions (1 mark each) and 3 Short Answer Questions (3 marks each).
            Tag each question with its Bloom's Taxonomy level (Recall, Application, or Analysis).

            Syllabus Content:
            {topic_text}
            """

            # Force structured JSON output so HTML never breaks
            schema = {
                "type": "OBJECT",
                "properties": {
                    "mcqs": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "question": {"type": "STRING"},
                                "options": {"type": "ARRAY", "items": {"type": "STRING"}},
                                "answer": {"type": "STRING"},
                                "bloom_level": {"type": "STRING"}
                            },
                            "required": ["question", "options", "answer", "bloom_level"]
                        }
                    },
                    "short_questions": {
                        "type": "ARRAY",
                        "items": {
                            "type": "OBJECT",
                            "properties": {
                                "question": {"type": "STRING"},
                                "answer_key": {"type": "STRING"},
                                "bloom_level": {"type": "STRING"}
                            },
                            "required": ["question", "answer_key", "bloom_level"]
                        }
                    }
                },
                "required": ["mcqs", "short_questions"]
            }

            try:
                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        response_schema=schema,
                        temperature=0.4
                    )
                )
                exam_data = json.loads(response.text)
                exam_data["meta"] = {
                    "school": school_name,
                    "subject": subject,
                    "grade": grade,
                    "total_marks": 14
                }
            except Exception as e:
                error = f"Error generating paper: {str(e)}"

    return render_template("index.html", exam=exam_data, error=error)

if __name__ == "__main__":
    app.run(debug=True)
