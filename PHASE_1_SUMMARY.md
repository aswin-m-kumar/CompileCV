# Phase 1 Summary: Supabase + Authentication

**Status**: ✅ Backend code complete. User configuration required.

---

## What's Complete ✅

### Database Schema

- 8 tables created with full RLS policies
- Located in: `backend/migrations/01_create_schema.sql`
- All tables enforce user isolation (can't access others' data)

### Backend Authentication

- JWT token validation in auth router
- Profile CRUD with RLS enforcement
- User ownership checks on all profile endpoints
- Dependency injection pattern for getting current user

### Backend Routers

- **auth.py**: Get current user, create/update profile, logout
- **profile.py**: Save/fetch/update/delete resume data
- Both enforce JWT authentication + user ownership

### Documentation

1. `PHASE_1_SUPABASE_SETUP.md` — Step-by-step setup instructions
2. `PHASE_1_CHECKLIST.md` — Testing guide with curl commands
3. `ARCHITECTURE.md` — System design decisions
4. Updated `README.md` — Links to all docs

---

## What You Need To Do 📋

**Time estimate: 20-30 minutes**

### 1️⃣ Create Supabase Project (5 min)

```
supabase.com → New Project → Choose region
```

Save these:

- Project URL: `https://your-project.supabase.co`
- Anon key: `eyJhbGc...`
- Service role key: `eyJhbGc...` (never commit to git!)

### 2️⃣ Create Database Schema (3 min)

1. In Supabase → SQL Editor → New Query
2. Copy `backend/migrations/01_create_schema.sql`
3. Paste into editor and run
4. Verify: 8 tables with 🔒 icon (RLS enabled)

### 3️⃣ Set Up Google OAuth (10 min)

1. Go to Google Cloud Console
2. Create project → Enable OAuth consent screen
3. Create OAuth 2.0 credentials (Web app)
4. Add redirect URI: `http://localhost:5173/auth/callback`
5. Save Client ID and Secret
6. In Supabase → Authentication → Google provider → Enable
7. Paste Client ID and Secret

### 4️⃣ Set Environment Variables (2 min)

Create `backend/.env`:

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
NIM_API_KEY=your-nim-key
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

Create `frontend/.env.local`:

```
VITE_API_URL=http://localhost:8000/api
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_KEY=your-anon-key
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

### 5️⃣ Test It (5 min)

```bash
docker-compose up
# Then follow PHASE_1_CHECKLIST.md for curl tests
```

---

## Key Files Created/Updated

| File                                      | Status     | Purpose                       |
| ----------------------------------------- | ---------- | ----------------------------- |
| `backend/migrations/01_create_schema.sql` | ✅ New     | 8 tables + RLS + indexes      |
| `backend/routers/auth.py`                 | ✅ Updated | JWT validation + endpoints    |
| `backend/routers/profile.py`              | ✅ Updated | Resume CRUD + RLS enforcement |
| `backend/requirements.txt`                | ✅ Updated | Added PyJWT for JWT decoding  |
| `PHASE_1_SUPABASE_SETUP.md`               | ✅ New     | Setup instructions            |
| `PHASE_1_CHECKLIST.md`                    | ✅ New     | Testing checklist             |
| `README.md`                               | ✅ Updated | Links to Phase 1 docs         |
| `ARCHITECTURE.md`                         | ✅ Updated | Auth design documented        |

---

## How Auth Works

### Google OAuth Flow (Frontend)

1. User clicks "Login with Google"
2. Supabase handles OAuth redirect
3. User authenticates with Google
4. Supabase returns JWT token
5. Frontend stores JWT in localStorage

### API Authentication (Backend)

1. Frontend sends JWT in `Authorization: Bearer <token>` header
2. Backend decodes JWT using Supabase key
3. Extracts `user_id` from JWT payload
4. Dependency function `get_current_user()` returns user_id
5. Endpoint checks: user can only access their own profile

### Data Security (RLS)

1. User A requests User B's resume
2. Backend sends query to Supabase: "SELECT \* FROM resumes WHERE user_id = user_b"
3. Supabase RLS policy checks: `auth.uid() = user_id`
4. Policy denies: `auth.uid()` (User A) ≠ `user_id` (User B)
5. Query returns empty result
6. Backend returns 403 Forbidden

---

## Testing Endpoints

After setting up, test with:

```bash
# Get current user (requires valid JWT token)
curl -H "Authorization: Bearer <your-jwt>" \
  http://localhost:8000/api/auth/me

# Save resume
curl -X POST \
  -H "Authorization: Bearer <your-jwt>" \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com",...}' \
  http://localhost:8000/api/profile/<user-id>

# Fetch resume
curl -H "Authorization: Bearer <your-jwt>" \
  http://localhost:8000/api/profile/<user-id>

# Try to access another user's data (should fail)
curl -H "Authorization: Bearer <your-jwt>" \
  http://localhost:8000/api/profile/<different-user-id>
# Expected: 403 Forbidden
```

See `PHASE_1_CHECKLIST.md` for full testing guide.

---

## Next: Phase 2

Once Phase 1 is complete:

- Test backend services (ai_service, latex_service, pdf_service)
- Wire services to resume router
- Create integration tests
- Test full resume generation

---

**Questions?** See:

- Setup issues → `PHASE_1_SUPABASE_SETUP.md`
- Testing issues → `PHASE_1_CHECKLIST.md`
- Design questions → `ARCHITECTURE.md`
