# HireLensBE ⚙️

**FastAPI backend for HireLens — handles resume parsing, rule-based scoring, keyword matching, and OpenAI-powered AI feedback.**

Live API: [hirelensbe.onrender.com](https://hirelensbe.onrender.com)  
Frontend: [hire-lens-lemon.vercel.app](https://hire-lens-lemon.vercel.app) · [Frontend Repo](https://github.com/GowthamU7/HireLens)

---

## Features

- **Resume Parsing** — Extracts text from `.pdf` and `.docx` files using PyMuPDF and python-docx
- **Rule-Based Scoring** — Scores resumes across 6 dimensions (sections, skills, action verbs, metrics, contact info, length) with no external API calls
- **Job Description Matching** — Two-component keyword + text overlap scoring against a curated tech keyword list
- **AI Feedback** — GPT-4.1-mini generates an overall assessment, improvement suggestions, rewritten summary, and stronger bullet examples
- **Bullet Rewriter** — Rewrites any individual resume bullet to be more achievement-oriented, optionally tailored to a job description
- **Graceful Degradation** — App runs without a database or OpenAI key configured; missing keys return clean error responses instead of crashing

---

## Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Language | Python 3.14 |
| PDF Parsing | PyMuPDF (`fitz`) |
| DOCX Parsing | python-docx |
| AI | OpenAI API (GPT-4.1-mini) |
| Database (optional) | SQLAlchemy + PostgreSQL |
| Validation | Pydantic v2 |
| Hosting | Render |

---

## Project Structure

```
HireLensBE/
├── app/
│   ├── config.py        # Loads OPENAI_API_KEY and DATABASE_URL from .env
│   ├── database.py      # SQLAlchemy engine and session setup (optional)
│   ├── main.py          # FastAPI app, CORS config, router registration
│   ├── models.py        # ORM model: ResumeAnalysis
│   └── schemas.py       # Pydantic schemas for request/response validation
├── routes/
│   ├── upload.py        # POST /api/upload-resume
│   └── analyze.py       # POST /api/analyze-resume, /match-job, /ai-feedback, /rewrite-bullet
├── services/
│   ├── parser_service.py         # PDF and DOCX text extraction
│   ├── scoring_service.py        # Rule-based resume scoring
│   ├── keyword_match_service.py  # JD keyword matching and overlap scoring
│   └── ai_service.py             # OpenAI GPT-4.1-mini integration
└── requirements.txt
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- An OpenAI API key (required for AI feedback features)
- A PostgreSQL database URL (optional — app runs without it)

### Installation

```bash
git clone https://github.com/GowthamU7/HireLensBE.git
cd HireLensBE
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
DATABASE_URL=postgresql://user:password@host:port/dbname  # optional
```

If `DATABASE_URL` is omitted, the app skips database setup and runs without persistence.  
If `OPENAI_API_KEY` is omitted, the `/ai-feedback` and `/rewrite-bullet` endpoints return a descriptive error instead of calling OpenAI.

### Running the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`.  
Interactive docs (Swagger UI) at `http://localhost:8000/docs`.

---

## API Reference

All endpoints are prefixed with `/api`.

### `POST /api/upload-resume`

Accepts a `.pdf` or `.docx` file and returns the extracted plain text.

**Request:** `multipart/form-data`
| Field | Type | Description |
|---|---|---|
| `file` | File | Resume file (`.pdf` or `.docx`) |

**Response:**
```json
{
  "filename": "resume.pdf",
  "extracted_text": "John Doe\njohn@example.com\n..."
}
```

---

### `POST /api/analyze-resume`

Scores a resume using rule-based analysis across 6 dimensions.

**Request body:**
```json
{ "resume_text": "..." }
```

**Response:**
```json
{
  "score": 78,
  "strengths": ["Sections detected: Skills, Experience, Education", "Strong technical skill coverage: python, react, docker"],
  "weaknesses": ["LinkedIn profile not detected"],
  "detected_skills": ["python", "react", "docker", "sql"],
  "detected_action_verbs": ["built", "developed", "optimized"],
  "word_count": 520
}
```

**Scoring Breakdown:**

| Dimension | Max Points | Method |
|---|---|---|
| Section completeness | 25 | Keyword detection for skills, experience, education, projects, summary |
| Technical skills | 20 | Match against 17 common tech skill keywords |
| Action verbs | 15 | Match against 15 action verbs |
| Measurable impact | 15 | Regex for numbers, percentages, dollar amounts |
| Contact & links | 10 | Checks for email `@`, `linkedin.com`, `github.com` |
| Resume length | 15 | Optimal range: 350–900 words |

---

### `POST /api/match-job`

Compares a resume against a job description and returns a match score with keyword analysis.

**Request body:**
```json
{
  "resume_text": "...",
  "job_description": "..."
}
```

**Response:**
```json
{
  "match_score": 72,
  "job_keywords": ["python", "docker", "aws", "react"],
  "matched_keywords": ["python", "react"],
  "missing_keywords": ["docker", "aws"],
  "recommendations": ["Consider adding these missing keywords where genuinely applicable: docker, aws"]
}
```

**Match Score Formula:**
- **70%** — fraction of the JD's tech keywords found in the resume
- **30%** — broader word-level overlap after stop-word filtering

---

### `POST /api/ai-feedback`

Generates AI-powered resume feedback using GPT-4.1-mini. Job description is optional.

**Request body:**
```json
{
  "resume_text": "...",
  "job_description": "..."
}
```

**Response:**
```json
{
  "raw_response": "{\"overall_assessment\": \"...\", \"improvement_suggestions\": [...], \"rewritten_summary\": \"...\", \"rewritten_bullets\": [...], \"missing_keywords\": [...]}"
}
```

The `raw_response` field contains a JSON string with the following keys:

| Key | Type | Description |
|---|---|---|
| `overall_assessment` | string | Short qualitative summary of the resume |
| `improvement_suggestions` | string[] | 5 concrete improvement suggestions |
| `rewritten_summary` | string | A rewritten professional summary |
| `rewritten_bullets` | string[] | 3 stronger bullet point examples |
| `missing_keywords` | string[] | Keywords important for the target role |

---

### `POST /api/rewrite-bullet`

Rewrites a single resume bullet to be stronger and more achievement-oriented.

**Request body:**
```json
{
  "bullet_text": "Worked on backend APIs for the application",
  "job_description": "..."
}
```

**Response:**
```json
{
  "raw_response": "{\"rewritten_bullet\": \"Engineered and deployed 12 RESTful API endpoints using FastAPI, reducing average response time by 35%\"}"
}
```

---

### `GET /`

Health check endpoint.

**Response:**
```json
{ "message": "AI Resume Analyzer backend is running" }
```

---

## Architecture

```
Incoming Request
       │
       ├── POST /api/upload-resume    → parser_service          (PyMuPDF / python-docx)
       ├── POST /api/analyze-resume   → scoring_service         (pure rule-based logic)
       ├── POST /api/match-job        → keyword_match_service   (keyword + overlap scoring)
       ├── POST /api/ai-feedback      → ai_service              (OpenAI GPT-4.1-mini)
       └── POST /api/rewrite-bullet   → ai_service              (OpenAI GPT-4.1-mini)
```

The database layer (`models.py`, `schemas.py`, `database.py`) is scaffolded and ready but not yet wired into any route — persistence can be added without breaking existing functionality.

---

## CORS

The following origins are whitelisted:

- `http://localhost:5173` (local Vite dev server)
- `http://127.0.0.1:5173`
- `https://hire-lens-lemon.vercel.app` (production frontend)

---

## Deployment

This project is hosted on **Render**. To deploy your own instance:

1. Push the repo to GitHub
2. Create a new **Web Service** on [Render](https://render.com)
3. Set the start command to:
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 10000
   ```
4. Add environment variables (`OPENAI_API_KEY`, `DATABASE_URL`) in the Render dashboard

---

## Author

Built by [GowthamU7](https://github.com/GowthamU7)
