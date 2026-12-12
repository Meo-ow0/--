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
media print styling)
