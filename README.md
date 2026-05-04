# CompileCV

**AI-powered resume builder with LaTeX compilation and NVIDIA NIM integration.**

AI rewrites job duties into professional bullet points. Generates beautiful PDFs with ATS-friendly formatting. Supports Google OAuth login.

---

## 🚀 Quick Start

### Option 1: Docker Compose (Recommended for Local Dev)

```bash
# Start everything: Supabase + FastAPI + Vite
docker-compose up

# Frontend: http://localhost:5173
# Backend: http://localhost:8000/docs (Swagger)
# Supabase: http://localhost:54321
```

### Option 2: Manual Setup

**Backend**:

```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py  # Runs on port 8000
```

**Frontend**:

```bash
cd frontend
npm install
npm run dev  # Runs on port 5173
```

---

## 📚 Documentation

| Document                                                   | Purpose                                                  |
| ---------------------------------------------------------- | -------------------------------------------------------- |
| **[ARCHITECTURE.md](ARCHITECTURE.md)**                     | System design, module structure, all decisions explained |
| **[PHASE_1_SUPABASE_SETUP.md](PHASE_1_SUPABASE_SETUP.md)** | Supabase + Google OAuth setup instructions               |
| **[PHASE_1_CHECKLIST.md](PHASE_1_CHECKLIST.md)**           | Testing checklist for Phase 1                            |
| **[PHASE_0_COMPLETE.md](PHASE_0_COMPLETE.md)**             | What's in the scaffold                                   |

**Start here**: Read [ARCHITECTURE.md](ARCHITECTURE.md) for system overview.

---

## 🏗️ Architecture Overview

```
Frontend (Vite + React)  ──API──>  Backend (FastAPI)
                                        │
                                        ├──> Supabase (Auth + DB)
                                        ├──> NVIDIA NIM (AI)
                                        └──> TeX Live (PDF)
```

| Component     | Tech                       | Purpose                              |
| ------------- | -------------------------- | ------------------------------------ |
| **Frontend**  | Vite + React + Zustand     | Multi-step form wizard               |
| **Backend**   | FastAPI + Python 3.11      | Modular services (AI, LaTeX, PDF)    |
| **Database**  | Supabase                   | User auth, resume data, RLS security |
| **AI Engine** | NVIDIA NIM (Llama 3.1 70B) | Rewrites job duties → bullet points  |
| **PDF**       | TeX Live + pdflatex        | Compiles LaTeX → PDF                 |

---

## 📁 Project Structure

### Backend (`backend/`)

```
main.py                 # FastAPI entry point
core/
  ├── config.py         # Environment variables
  └── supabase_client.py # Singleton Supabase client
routers/
  ├── auth.py           # JWT validation, user endpoints
  ├── profile.py        # Resume CRUD (with RLS)
  └── resume.py         # AI rewriting, PDF generation
services/
  ├── ai_service.py     # NVIDIA NIM API calls
  ├── latex_service.py  # Jinja2 rendering + LaTeX escaping
  └── pdf_service.py    # pdflatex compilation + error UX
schemas/
  └── resume_schema.py  # Pydantic models
templates/
  └── ats_template.tex.j2 # LaTeX template
tests/
  ├── test_ai_service.py
  ├── test_latex_service.py
  └── test_pdf_service.py
migrations/
  └── 01_create_schema.sql # Database schema + RLS
```

### Frontend (`frontend/src/`)

```
pages/
  ├── Dashboard.jsx     # Landing page
  ├── Wizard.jsx        # Multi-step form controller
  └── Output.jsx        # PDF download + error handling
components/wizard/
  ├── BasicInfoStep.jsx
  ├── ExperienceStep.jsx  # With AI bullet rewriting
  ├── ProjectsStep.jsx    # With AI rewriting
  ├── EducationStep.jsx
  ├── SkillsStep.jsx
  └── SummaryStep.jsx     # With AI draft + approval
services/
  └── api.js            # Centralized API client
store/
  └── resumeStore.js    # Zustand + localStorage
```

---

## 🔐 Authentication

### Local Dev with Google OAuth

1. **Set up Supabase** (see [PHASE_1_SUPABASE_SETUP.md](PHASE_1_SUPABASE_SETUP.md))
2. **Enable Google OAuth** in Supabase
3. **Frontend**: User clicks "Login with Google"
4. **Backend**: Validates JWT token in Authorization header
5. **RLS**: Supabase policies ensure users can only access their own data

---

## 🧪 Testing

### Run Tests

```bash
cd backend
pytest tests/ -v
```

### Manual Testing

```bash
# Get JWT token (from frontend login)
TOKEN="eyJhbGciOiJIUzI1NiIs..."

# Test protected endpoint
curl -H "Authorization: Bearer $TOKEN" \
  http://localhost:8000/api/auth/me
```

See [PHASE_1_CHECKLIST.md](PHASE_1_CHECKLIST.md) for full testing guide.

---

## 📦 Environment Variables

### Backend (`.env`)

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
NIM_API_KEY=your-nim-api-key
NIM_MODEL=meta/llama-3.1-70b-instruct
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5173
```

### Frontend (`.env.local`)

```
VITE_API_URL=http://localhost:8000/api
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_KEY=your-anon-key
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

All required vars documented in [.env.example](.env.example).

---

## 🚀 Deployment

### Frontend (Vercel)

```bash
git push origin main
# Auto-deploys from GitHub
# Set VITE_API_URL in Vercel dashboard
```

### Backend (OCI ARM or Render)

- Dockerfile includes TeX Live
- Run as systemd service (auto-restart)
- Set environment variables in cloud console

### Database (Supabase)

- Managed postgres + auth
- RLS enforced on all tables
- Auto backups included

See [ARCHITECTURE.md](ARCHITECTURE.md) for deployment details.

---

## 🔑 Key Features

✅ **AI-Powered Rewrites**

- Job duties → professional bullet points
- No fabricated metrics (prevents hallucination)
- Uses Llama 3.1 70B Instruct

✅ **Beautiful PDF Generation**

- ATS-friendly LaTeX template
- LaTeX escaping for special characters
- Error UX: returns .tex + Overleaf link

✅ **Multi-Step Form**

- Persists to localStorage
- Resume survives page refresh
- 6 wizard steps (basic info → skills → summary)

✅ **Row-Level Security**

- Users can only access their own data
- Enforced by Supabase RLS policies
- No manual authorization checks needed

✅ **Modular Architecture**

- Services isolated (ai, latex, pdf)
- Each independently testable
- Clear module boundaries

---

## 📋 Development Workflow

1. **Read** [ARCHITECTURE.md](ARCHITECTURE.md) (system overview)
2. **Complete Phase 1** (Supabase setup - see [PHASE_1_SUPABASE_SETUP.md](PHASE_1_SUPABASE_SETUP.md))
3. **Run tests** (`pytest tests/` in backend)
4. **Start dev stack** (`docker-compose up`)
5. **Test endpoints** (see [PHASE_1_CHECKLIST.md](PHASE_1_CHECKLIST.md))
6. **Build features** (backend → frontend)

---

## 🐛 Troubleshooting

**PDF won't compile?**

- Check LaTeX escaping (special chars like & % $ # \_ { } ~ ^ \)
- Error message shows .tex source - paste into [Overleaf](https://www.overleaf.com) to debug

**RLS blocking queries?**

- Verify JWT token is valid
- Check user_id matches token's `sub` claim
- Run RLS verification queries (see [PHASE_1_CHECKLIST.md](PHASE_1_CHECKLIST.md))

**AI generating hallucinated metrics?**

- Temperature set to 0.3 (low = consistent)
- System prompt forbids fabricating metrics
- If still happening: check SYSTEM_PROMPT in ai_service.py

See [ARCHITECTURE.md](ARCHITECTURE.md#troubleshooting) for more.

---

## 📞 Support

- **Issues**: Open a GitHub issue
- **Questions**: See docs first (ARCHITECTURE.md, PHASE_1_SUPABASE_SETUP.md)
- **Setup help**: See PHASE_1_CHECKLIST.md

---

## 📄 License

MIT

---

**Last Updated**: May 4, 2026  
**Status**: Phase 1 (Supabase + Auth) ready for setup ✅
