# CompileCV Architecture

**Single source of truth for system design, module structure, and deployment targets.**

---

## System Overview

```
┌─────────────────┐
│  Frontend       │  Vite + React + Zustand + Tailwind
│  (Vercel)       │  - Multi-step wizard form
└────────┬────────┘  - localStorage state persistence
         │ API calls (fetch)
         ↓
┌─────────────────┐
│  Backend        │  FastAPI + Python 3.11
│  (OCI ARM/      │  - Modular service layer
│   Render)       │  - Strict module boundaries
└────────┬────────┘  - Error UX prioritized
         │
    ┌────┴──────┬──────────┐
    ↓           ↓          ↓
┌─────────┐ ┌────────┐ ┌─────────────┐
│Supabase │ │ NIM    │ │ LaTeX       │
│(Auth +  │ │(llama- │ │(pdflatex +  │
│DB)      │ │3.1-70b)│ │TexLive)     │
└─────────┘ └────────┘ └─────────────┘
```

---

## Revised Architecture (TL;DR)

| Component                 | Tech                                | Deployment        |
| ------------------------- | ----------------------------------- | ----------------- |
| Frontend                  | Vite + React + Tailwind + shadcn/ui | Vercel            |
| Backend                   | FastAPI + modular services          | OCI ARM or Render |
| Database + Auth + Storage | Supabase                            | Managed           |
| AI Engine                 | NVIDIA NIM (Llama 3.1 70B Instruct) | NVIDIA cloud      |
| LaTeX → PDF               | TeX Live + pdflatex                 | Same backend      |

---

## Module Structure (The Debuggable Version)

Strict separation means isolated failures. When something breaks, you know exactly which file to open.

### Backend (`backend/`)

```
backend/
├── main.py                      # FastAPI app entry point
│                                # Router registration only
│                                # Middleware (CORS)
│                                # Health check endpoint
│
├── core/
│   ├── config.py               # Environment variables (centralized)
│   │                           # SUPABASE_URL, NIM_API_KEY, etc.
│   └── supabase_client.py      # Singleton Supabase client
│                               # get_supabase() for dependency injection
│
├── routers/
│   ├── auth.py                 # /api/auth/* endpoints
│   │                           # - POST /login
│   │                           # - POST /token-refresh
│   │                           # - POST /logout
│   │                           # - GET /me (current user)
│   │
│   ├── profile.py              # /api/profile/* endpoints
│   │                           # - GET /{user_id}
│   │                           # - POST /{user_id} (save)
│   │                           # - PUT /{user_id} (update)
│   │                           # - DELETE /{user_id}
│   │
│   └── resume.py               # /api/resume/* endpoints
│                               # - POST /rewrite-bullets (AI)
│                               # - POST /rewrite-project (AI)
│                               # - POST /draft-summary (AI)
│                               # - POST /generate-pdf (compile)
│                               # - POST /save-snapshot (version)
│
├── services/
│   ├── ai_service.py           # NVIDIA NIM API calls
│   │                           # - 3 prompt templates
│   │                           # - SYSTEM_PROMPT (no hallucination)
│   │                           # - Low temperature (0.3)
│   │                           # - Error handling
│   │
│   ├── latex_service.py        # Jinja2 template rendering
│   │                           # - escape_latex() utility
│   │                           # - Photo/link logic
│   │                           # - Context preparation
│   │
│   └── pdf_service.py          # pdflatex subprocess
│                               # - Compilation handling
│                               # - Error extraction & UX
│                               # - Temp file cleanup
│
├── schemas/
│   └── resume_schema.py        # Pydantic models
│                               # - Contract layer
│                               # - Type safety
│                               # - Validation rules
│
├── templates/
│   └── ats_template.tex.j2    # Jinja2 LaTeX template
│                               # - ATS-friendly design
│                               # - Photo support
│                               # - Link handling
│
├── tests/
│   ├── test_ai_service.py      # AI service unit tests
│   ├── test_latex_service.py   # LaTeX rendering + escaping
│   └── test_pdf_service.py     # PDF compilation + error handling
│
├── requirements.txt            # Python dependencies
├── Dockerfile                  # Container with TeX Live
└── .env (not in git)          # Local secrets
```

**Key Design Principle**: Services never import from each other. Each is a black box:

- `ai_service.py` failing ≠ `latex_service.py` failing
- Test one service, deploy one service, debug one service

### Frontend (`frontend/`)

```
frontend/
├── src/
│   ├── main.jsx                # React entry point
│   ├── App.jsx                 # Router (Dashboard → Wizard → Output)
│   ├── index.css               # Global styles (CSS vars)
│   │
│   ├── pages/
│   │   ├── Dashboard.jsx       # Landing page
│   │   ├── Wizard.jsx          # Multi-step form controller
│   │   └── Output.jsx          # PDF download + error handling
│   │
│   ├── components/
│   │   ├── wizard/
│   │   │   ├── BasicInfoStep.jsx      # Name, email, phone, location, summary
│   │   │   ├── ExperienceStep.jsx     # Jobs with AI bullet rewriting
│   │   │   ├── ProjectsStep.jsx       # Projects with AI rewriting
│   │   │   ├── EducationStep.jsx      # Degrees
│   │   │   ├── SkillsStep.jsx         # Skills (tag input)
│   │   │   └── SummaryStep.jsx        # AI draft with approval
│   │   └── ui/                        # shadcn/ui components (future)
│   │
│   ├── services/
│   │   └── api.js              # Centralized API client
│   │                           # - All fetch calls in one place
│   │                           # - Error handling
│   │                           # - Token management
│   │
│   └── store/
│       └── resumeStore.js      # Zustand store
│                               # - Multi-step form state
│                               # - localStorage persistence
│                               # - Survives page refresh
│
├── public/                     # Static assets
├── index.html                  # HTML entry point
├── package.json                # Dependencies (React, Router, Zustand)
├── vite.config.js              # Vite config + /api proxy
├── .eslintrc.json              # ESLint rules
├── Dockerfile                  # Node 18 container
└── .env.local (not in git)     # VITE_API_URL
```

**Key Design Principle**: Wizard state persists to localStorage. On page refresh:

- Form data is restored
- User doesn't lose work
- Zustand + localStorage middleware handles it automatically

### Infrastructure

```
./
├── docker-compose.yml          # Local dev stack
│                               # - Supabase (postgres)
│                               # - FastAPI (port 8000)
│                               # - Vite (port 5173)
│
├── .github/workflows/
│   └── lint-test.yml           # CI/CD pipeline
│                               # - On every push & PR
│                               # - Backend: pytest
│                               # - Frontend: eslint + build
│
├── .env.example                # Template for all required vars
├── .gitignore                  # Standard Python + Node ignores
├── README.md                   # Quick start guide
└── ARCHITECTURE.md             # This file
```

---

## Revised Phase Plan

### Phase 0: Project Scaffold ✅ COMPLETE

- [x] Monorepo structure (frontend/ + backend/)
- [x] .env.example with all required keys documented
- [x] GitHub Actions: lint + test on every PR
- [x] Docker Compose for local dev (Supabase local emulator + FastAPI + Vite on one `docker-compose up`)
- [x] Folder structure matches module design above
- [x] LaTeX escaping utility (prevent pdflatex crashes)

### Phase 1: Auth + DB

- [ ] Supabase: enable RLS on all tables
  - [ ] `users` table (managed by Supabase Auth)
  - [ ] `resumes` table (user_id, data, created_at)
  - [ ] `resume_snapshots` table (id, user_id, latex_content, created_at)
- [ ] RLS policies: users can only read/write their own data
- [ ] Supabase JWT setup (token in Authorization header)
- [ ] Frontend: AuthContext for login/logout
- [ ] Backend: auth router wired to Supabase

### Phase 2: Backend Services (build in isolation, test in isolation)

- [ ] `ai_service.py`: test with hardcoded input before wiring to routes
  - [ ] Test bullet rewriting (metrics preserved, no hallucination)
  - [ ] Test project rewriting (technical focus)
  - [ ] Test summary drafting (first person, no generic filler)
- [ ] `latex_service.py`: test template rendering with dummy data
  - [ ] Verify all edge cases (no photo, no certs, single vs multiple jobs)
  - [ ] Test LaTeX escaping (special characters don't crash)
- [ ] `pdf_service.py`: test pdflatex subprocess
  - [ ] Handle compilation failures: return .tex + error log + Overleaf link
  - [ ] Test with intentionally broken LaTeX
- [ ] Wire all three into `resume.py` router

### Phase 3: Frontend Wizard

- [ ] Zustand store fully connected to localStorage (already done)
- [ ] Each wizard step = independent component
- [ ] AI rewrite buttons: call `/api/resume/rewrite-bullets` and `/api/resume/rewrite-project`
- [ ] Summary step: call `/api/resume/draft-summary`, show "AI Draft — edit before saving"
- [ ] Form validation + error handling
- [ ] Disable "Complete" if required fields empty

### Phase 4: Output Page + PDF Generation

- [ ] Show raw .tex in `<CodeBlock>` with syntax highlighting
- [ ] "Download .tex" button (download as file)
- [ ] "Download PDF" button (hits `/api/resume/generate-pdf`)
- [ ] On PDF failure: show error + .tex source + Overleaf link
- [ ] Template selector (ATS active; others disabled with tooltip "Coming Soon")
- [ ] Save snapshot to `/api/resume/save-snapshot` (optional)

### Phase 5: Deployment

- [ ] OCI ARM backend
  - [ ] Install TeX Live + Python 3.11 + uvicorn
  - [ ] Run as systemd service (auto-restart)
  - [ ] Dockerfile uses multi-stage build for smaller image
- [ ] Vercel frontend
  - [ ] Connect GitHub repo
  - [ ] Auto-deploy on push to `main`
  - [ ] Set `VITE_API_URL` environment variable
- [ ] Supabase production
  - [ ] Dedicated database (not emulator)
  - [ ] Enable backups
  - [ ] Set up email confirmation

---

## Key Design Decisions

### 1. No Hallucination Constraints (AI Service)

Every SYSTEM_PROMPT includes explicit rules:

```
- Quantify results where the user has already provided numbers.
  Do NOT invent metrics.
- If no metric is provided, write the bullet without one.
  Never fabricate percentages, user counts, or dollar values.
- If the user's input is too vague to rewrite meaningfully,
  output it cleaned up as-is. Never pad with generic filler
  phrases like 'contributed to team success'.
```

**Why**: Fabricated metrics on resumes can disqualify candidates or damage trust.

### 2. LaTeX Escaping Before Rendering (LaTeX Service)

User types: `"R&D Engineer at C&C Systems"`  
Without escaping: pdflatex crashes with cryptic error  
With escaping: `"R\&D Engineer at C\&C Systems"` (safe)

Escapes: `& % $ # _ { } ~ ^ \`

**Why**: One function, applied to ALL user input, prevents 3 debugging sessions.

### 3. Module Isolation (All Services)

- `ai_service.py` knows nothing about LaTeX
- `latex_service.py` knows nothing about PDF compilation
- Each service can be tested, debugged, deployed independently

**Why**: When something breaks, you know exactly which file to open.

### 4. Error UX (PDF Service)

pdflatex compilation fails (missing package, syntax error, etc.):

- Don't just show: "Error generating PDF"
- Instead show:
  1. The error message extracted from pdflatex log
  2. The raw .tex file
  3. Link to Overleaf: "Paste here to debug"

**Why**: Users aren't LaTeX experts. This saves support headaches.

### 5. Wizard State Persists (Frontend Store)

User fills form, browser crashes, page refresh:

- Zustand + localStorage middleware restores state
- User doesn't lose work

**Why**: Mobile users have unstable connections. Better UX.

### 6. Centralized API Client (Frontend Services)

All fetch calls in `src/services/api.js`:

- One place to change base URL
- One place to add auth headers
- One place to handle errors

**Why**: DRY principle. No duplicated fetch logic across components.

### 7. RLS on All Supabase Tables (Phase 1)

Don't skip RLS. Example:

```sql
CREATE POLICY "users can only read their own resumes"
  ON resumes FOR SELECT
  USING (auth.uid() = user_id);
```

**Why**: Without it, any authenticated user can read other users' resumes.

---

## Environment Variables

All required vars documented in `.env.example`. No guessing.

### Backend (`.env`)

```
# Supabase
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-public-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key

# NVIDIA NIM
NIM_API_KEY=your-nim-api-key
NIM_API_BASE=https://api.nvcf.nvidia.com/v2/nims
NIM_MODEL=meta/llama-3.1-70b-instruct

# Application
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5173
LATEX_COMPILER=pdflatex
```

### Frontend (`.env.local`)

```
VITE_API_URL=http://localhost:8000/api
```

### Production

- **Vercel**: Set `VITE_API_URL` in dashboard
- **OCI**: Set `SUPABASE_URL`, `SUPABASE_KEY`, `NIM_API_KEY` as environment variables

---

## Deployment Targets

### Frontend

- **Local dev**: `npm run dev` (port 5173, via Vite)
- **Production**: Vercel (auto-deploy on push to `main`)
  - Zero config needed (Vite automatically detected)
  - Set `VITE_API_URL` environment variable
  - Auto-scales, CDN included

### Backend

- **Local dev**: `python main.py` (port 8000, via Uvicorn)
- **Production**: OCI ARM or Render
  - Dockerfile includes TeX Live (required for pdflatex)
  - Run as systemd service (auto-restart on crash)
  - 2GB RAM minimum (TeX Live needs ~500MB, Python ~200MB, buffer for AI calls)

### Database

- **Local dev**: Supabase local emulator (via Docker Compose)
- **Production**: Supabase managed (postgres + auth + storage)
  - Backups handled automatically
  - RLS enforced

### AI

- **Local dev**: NVIDIA NIM API (requires API key)
  - Dev API: free tier available
- **Production**: Same API (no local alternative)

---

## Testing Strategy

### Backend Tests

```bash
cd backend
pytest tests/ -v
```

Run tests for each service in isolation:

- `test_ai_service.py`: Mock NIM responses, test prompt logic
- `test_latex_service.py`: Test template rendering + LaTeX escaping
- `test_pdf_service.py`: Test pdflatex subprocess + error handling

### Frontend Tests

```bash
cd frontend
npm run lint
npm run build  # Catches runtime errors
```

Manual testing:

- Fill out wizard, refresh page → state restored from localStorage
- Submit form → API calls made
- Invalid LaTeX → error page shows .tex + Overleaf link

### GitHub Actions

- Runs on every PR + push to `main`
- Fails if tests fail or linting errors
- No messy commit history (catch issues early)

---

## Quick Start

### Local Dev (One Command)

```bash
docker-compose up
```

Then:

- Frontend: http://localhost:5173
- Backend: http://localhost:8000/docs (Swagger)
- Supabase: http://localhost:54321 (SQL editor)

### Without Docker

Backend:

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
export SUPABASE_URL=... SUPABASE_KEY=... NIM_API_KEY=...
python main.py
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

---

## Troubleshooting

### pdflatex crashes on special characters

**Fix**: Ensure LaTeX escaping is enabled in `latex_service.py`

- Check: `escape_latex()` is called on all user input
- Test: `test_resume_with_special_chars_escapes()` passes

### PDF generation returns error instead of PDF

**Expected behavior**: If compilation fails:

1. Return HTTP 200 with JSON: `{ error: "...", latex_source: "..." }`
2. Frontend shows error + .tex + Overleaf link
3. User pastes into Overleaf, debugs, comes back

### Wizard state lost on refresh

**Fix**: Check localStorage in browser DevTools

- Should have key: `compilecv-wizard`
- If not: Zustand store not persisting (check `resumeStore.js`)

### AI generates hallucinated metrics

**Fix**: Check SYSTEM_PROMPT in `ai_service.py`

- Temperature set to 0.3 (low = more consistent)
- Prompt includes: "Never fabricate percentages, user counts, or dollar values"
- If still happening: NIM model may need tuning

---

## Future Enhancements

- [ ] Multiple resume templates (Creative, Minimal, etc.)
- [ ] Export to DOCX, Google Docs
- [ ] Auto-fill from LinkedIn
- [ ] Cover letter generator
- [ ] Resume scoring / ATS compatibility checker
- [ ] Collaboration (share resume with recruiter)

---

**Last Updated**: May 4, 2026  
**Maintainer**: CompileCV Team  
**Questions?** See README.md or open an issue on GitHub.
