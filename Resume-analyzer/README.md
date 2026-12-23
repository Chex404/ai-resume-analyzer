# AI Resume Analyzer

An end-to-end **resume analysis web application** that extracts key information from resumes, evaluates skill coverage, and optionally matches resumes against a job description, with transparent, explainable scoring.

Built with **FastAPI (backend)** and **React (frontend)**, this project focuses on **engineering clarity, realistic heuristics, and thoughtful design decisions**, rather than black-box AI.

---

## Features

### Resume Parsing
- Upload resumes in **PDF format**
- Extracts:
  - Name (via spaCy NER)
  - Email and phone number (regex-based)
  - Skills (keyword-based extraction)

### Resume Scoring
The resume is evaluated on three dimensions:

1. **Skill Coverage**
   - **Job Description–aware** if a JD is provided
   - **Domain-based fallback** if no JD is given  
   - Avoids unfair global scoring across unrelated domains (e.g., hospitality vs software)

2. **Impact Score**
   - Measures use of strong **action verbs**
   - Encourages result-oriented resume language

3. **Readability Score**
   - Estimates readability and grade level
   - Helps assess clarity and accessibility of the resume

### Job Description Matching (Optional)
If a job description is provided:
- Computes a **match score**
- Identifies:
  - Matched skills
  - Missing skills
- Adjusts skill coverage logic accordingly

### Frontend UI
- Clean React-based interface
- Supports:
  - Resume upload
  - Optional job description input
  - Clear visualization of scores and skills
- Explicitly explains *how* each score was calculated

---

## Architecture

### Backend (FastAPI)

```
backend/
├── app/
│ ├── api/ 
│ ├── services/ 
│ ├── preprocessing/ 
│ ├── scoring/ 
│ └── parser/

```

### Frontend (React)

```
frontend/
├── src/
│ ├── App.jsx # Main UI logic
│ └── index.css # Styling

```

---

## Design Philosophy

This project deliberately avoids opaque “AI magic”.

Key design decisions:
- **Explainability over black-box models**
- **JD-aware scoring** instead of generic skill counting
- **Domain inference fallback** when no job description is provided
- Clear separation of concerns across parsing, preprocessing, and scoring

The goal is to build something **realistic, interpretable, and extensible**.

---

## Tech Stack

**Backend**
- Python
- FastAPI
- spaCy
- Uvicorn

**Frontend**
- React
- Axios
- HTML / CSS

---

## Running Locally

### Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The backend server runs at: http://127.0.0.1:8000

Interactive API documentation is available at: http://127.0.0.1:8000/docs

---

### Frontend

To start the frontend:
```bash
cd frontend
npm install
npm run dev
```

Frontend runs at: http://localhost:5173

---

### Tests

```bash
pip install pytest httpx   # with the backend virtual environment active
python -m pytest tests     # from the Resume-analyzer folder
```

---

## Future Improvements

- Semantic skill matching using embeddings
- Improved domain inference
- Skill weighting based on experience level
- DOCX resume support
- User accounts and result persistence

---

## License

This project is licensed under the MIT License.


