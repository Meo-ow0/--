<div align="center">

# ExamCraft Studio

**Turn chapter notes or syllabus PDFs into print-ready question papers in seconds.**

![Python](https://img.shields.io/badge/Python-3.10+-0f172a?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-Backend-2563eb?style=flat-square&logo=flask&logoColor=white)
![Gemini](https://img.shields.io/badge/Gemini_API-google--genai-059669?style=flat-square)

</div>

---

### What it does

Formatting exam papers by hand eats up way too much time. **ExamCraft Studio** is a lightweight Flask web app built for teachers to generate structured question papers—complete with a marking scheme—directly from pasted notes or uploaded PDFs.

- **Custom Blueprints:** Set exact question counts and marks per section (MCQs, Short Answer, Long Answer) with automatic total-marks calculation.
- **PDF & Text Support:** Paste syllabus notes directly or upload a text-based chapter PDF (extracts up to the first 10 pages).
- **Bloom's Taxonomy Tags:** Every generated question is tagged as `Recall`, `Application`, or `Analysis` (and hidden automatically when printing).
- **Live Paper Editor:** Toggle **Edit Paper** to tweak any question, option, or header inline, add/delete questions on the fly, upload a school logo, or attach diagrams to specific questions.
- **Print-Ready Output:** Clean serif exam layout with a toggle to include or hide the teacher's answer key when printing or saving as a PDF.

---

### Project Structure

```text
exam-generator/
├── app.py               # Flask routes, PDF text extraction & Gemini structured JSON call
├── templates/
│   └── index.html       # UI, live inline editor, and print-ready stylesheet
├── .env                 # Local API key (not committed to Git)
└── README.md
Quick Start
1. Clone & enter the folder
git clone <your-repo-url>
cd exam-generator
2. Install dependencies
pip install flask google-genai pypdf python-dotenv
3. Add your Gemini API key
Create a .env file in the project root (or set it in your terminal environment):
GEMINI_API_KEY=your_api_key_here
(Note: If using .env, make sure from dotenv import load_dotenv; load_dotenv() is at the top of app.py.)
4. Run the server
python app.py
Open http://127.0.0.1:5000 in your browser.
Tips for Best Results
Use selectable PDFs: Scanned image-only PDFs won't extract text via pypdf—paste the chapter summary into the text box instead.
Check your browser print settings: When clicking Print / Save PDF, uncheck Headers and footers in your browser's print dialog so the local URL doesn't appear at the top/bottom of the exam sheet.
Tech Stack
Backend: Python, Flask
AI & Schema Enforcement: Google GenAI SDK (google-genai) with structured JSON output
PDF Parsing: pypdf
Frontend: Vanilla HTML/CSS/JS (contentEditable + @media print styling)
