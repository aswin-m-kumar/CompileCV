# Phase 1 Checklist: Supabase + Auth Setup

**Goal**: Complete database schema, RLS policies, and authentication configuration.

---

## ✅ Completed: Code Implementation

- [x] **Database Schema** (`backend/migrations/01_create_schema.sql`)
  - [x] 8 tables created (user_profiles, skills, experience, projects, education, certifications, resume_snapshots, resumes)
  - [x] RLS enabled on all tables
  - [x] RLS policies: users can only CRUD their own data
  - [x] Indexes for performance
  - [x] Auto-updating `updated_at` timestamps

- [x] **Auth Router** (`backend/routers/auth.py`)
  - [x] JWT token validation from Authorization header
  - [x] `get_current_user()` dependency
  - [x] GET `/api/auth/me` — get authenticated user info
  - [x] POST `/api/auth/profile` — create/update profile
  - [x] POST `/api/auth/logout` — logout (client discards token)
  - [x] Supabase JWT decoding

- [x] **Profile Router** (`backend/routers/profile.py`)
  - [x] GET `/api/profile/{user_id}` — fetch user's resume
  - [x] POST `/api/profile/{user_id}` — save/create resume
  - [x] PUT `/api/profile/{user_id}` — partial update
  - [x] DELETE `/api/profile/{user_id}` — delete resume
  - [x] JWT authentication on all endpoints
  - [x] User ownership validation (can only access own profile)

- [x] **Dependencies**
  - [x] Added `PyJWT==2.8.1` to `requirements.txt`

- [x] **Documentation**
  - [x] `PHASE_1_SUPABASE_SETUP.md` — step-by-step Supabase + Google OAuth setup

---

## 📋 To Complete: Configuration (Do These Steps)

### Part 1: Create Supabase Project

- [x] Create project at supabase.com
- [ ] Save project URL
- [ ] Save anon key and service role key

### Part 2: Database Schema

- [x] Copy `backend/migrations/01_create_schema.sql`
- [x] Run in Supabase SQL Editor
- [x] Verify 8 tables created with RLS enabled
- [x] Verify indexes created

### Part 3: Google OAuth Setup

- [ ] Create Google Cloud Project
- [ ] Create OAuth 2.0 credentials
- [ ] Add redirect URIs:
  - [ ] `http://localhost:5173/auth/callback` (local dev)
  - [ ] `https://compilecv.vercel.app/auth/callback` (prod, if ready)
- [ ] Enable Google provider in Supabase
- [ ] Paste Client ID and Secret into Supabase

### Part 4: Environment Variables

- [ ] Create `backend/.env` with:
  ```
  SUPABASE_URL=...
  SUPABASE_KEY=...
  SUPABASE_SERVICE_ROLE_KEY=...
  NIM_API_KEY=...
  GOOGLE_CLIENT_ID=...
  GOOGLE_CLIENT_SECRET=...
  ```
- [ ] Create `frontend/.env.local` with:
  ```
  VITE_API_URL=http://localhost:8000/api
  VITE_SUPABASE_URL=...
  VITE_SUPABASE_KEY=...
  VITE_GOOGLE_CLIENT_ID=...
  ```

### Part 5: Test Authentication

- [ ] Start stack: `docker-compose up`
- [ ] Test GET `/api/auth/me` (should get 401 without token)
- [ ] Test GET `/api/auth/me` with valid JWT (should get user info)
- [ ] Test POST `/api/profile/{user_id}` to save resume
- [ ] Verify RLS: create user A, try to access user B's profile (should fail)

---

## 🧪 Manual Testing Checklist

### Local Dev (with Docker Compose)

```bash
docker-compose up
```

Then test each endpoint:

#### 1. Get Current User (No Auth)

```bash
curl http://localhost:8000/api/auth/me
# Expected: 401 Unauthorized
```

#### 2. Get Current User (With Valid JWT)

```bash
# First, get a JWT token from Supabase (frontend OAuth login)
# Then:
curl -H "Authorization: Bearer <your-jwt-token>" \
  http://localhost:8000/api/auth/me
# Expected: 200 OK with user data
```

#### 3. Save Profile

```bash
curl -X POST \
  -H "Authorization: Bearer <your-jwt-token>" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "555-1234",
    "location": "San Francisco",
    "summary": "Experienced engineer",
    "skills": ["Python", "React"],
    "experience": [],
    "projects": [],
    "education": [],
    "template": "ats"
  }' \
  http://localhost:8000/api/profile/<your-user-id>
# Expected: 200 OK with saved resume
```

#### 4. Fetch Profile

```bash
curl -H "Authorization: Bearer <your-jwt-token>" \
  http://localhost:8000/api/profile/<your-user-id>
# Expected: 200 OK with resume data
```

#### 5. RLS Test (Access Another User's Data)

```bash
# Get User A's JWT token
# Try to access User B's profile
curl -H "Authorization: Bearer <user-a-jwt>" \
  http://localhost:8000/api/profile/<user-b-id>
# Expected: 403 Forbidden
```

#### 6. Verify RLS in Database

Open Supabase SQL Editor and run:

```sql
-- Check RLS is enabled
SELECT tablename, rowsecurity
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY tablename;
-- All should show: true

-- Check policies exist
SELECT policyname, tablename
FROM pg_policies
WHERE schemaname = 'public'
ORDER BY tablename;
```

---

## 🚨 Troubleshooting

### "Invalid token: No user ID in token"

- Check: JWT token is from Supabase (not from a different provider)
- Check: Token is valid and not expired
- Check: Payload contains `sub` claim

### RLS policies not working

- Check: RLS is enabled on table: `ALTER TABLE ... ENABLE ROW LEVEL SECURITY;`
- Check: Policy uses correct `auth.uid()` function
- Test: Temporarily disable RLS to isolate issue

### "You can only access your own profile"

- Check: `user_id` in URL matches JWT token's user
- Check: User is actually authenticated (valid token)

### Database connection timeout

- Check: Supabase service is running
- Check: Network connectivity
- Check: Credentials are correct

---

## 📚 Key Files for Phase 1

| File                                      | Purpose                         |
| ----------------------------------------- | ------------------------------- |
| `backend/migrations/01_create_schema.sql` | Database schema + RLS           |
| `backend/routers/auth.py`                 | JWT validation + user endpoints |
| `backend/routers/profile.py`              | Resume CRUD + RLS enforcement   |
| `backend/core/supabase_client.py`         | Singleton Supabase client       |
| `PHASE_1_SUPABASE_SETUP.md`               | Setup instructions              |
| `requirements.txt`                        | PyJWT dependency                |

---

## ✅ Phase 1 Complete When

- [ ] All 8 database tables created
- [ ] RLS policies verified on all tables
- [ ] Google OAuth working in Supabase
- [ ] JWT validation working in auth router
- [ ] Profile CRUD endpoints return 200 OK
- [ ] RLS test confirms users can't access others' data
- [ ] Environment variables set in `.env` files

---

## Next: Phase 2

Once Phase 1 is complete:

- [ ] Test backend services in isolation (ai_service, latex_service, pdf_service)
- [ ] Wire services to resume router endpoints
- [ ] Create integration tests
- [ ] Test full resume generation flow

---

**Estimated Time to Complete**: 20-30 minutes  
**Status**: Ready for configuration (code done) ✅
