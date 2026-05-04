# Phase 1: Supabase Setup Guide

**Goal**: Set up Supabase database schema + RLS policies + Google OAuth authentication.

**Time estimate**: 15-20 minutes

---

## Part 1: Create Supabase Project

1. Go to [supabase.com](https://supabase.com)
2. Click **"New Project"**
3. Fill in:
   - **Organization**: Create one if needed
   - **Project name**: `compilecv` (or similar)
   - **Database password**: Generate a strong one, save it safely
   - **Region**: Choose closest to your users (e.g., us-east-1)
4. Wait ~2 minutes for project to initialize
5. You'll see the Supabase dashboard

---

## Part 2: Create Database Schema

### Option A: Using SQL Editor (Recommended)

1. In Supabase dashboard, go to **SQL Editor** (left sidebar)
2. Click **"New Query"**
3. Open [backend/migrations/01_create_schema.sql](../migrations/01_create_schema.sql) in your editor
4. Copy the entire contents
5. Paste into Supabase SQL Editor
6. Click **"Run"**
7. Wait for all queries to execute successfully (green checkmarks)

**Verify**: In **Table Editor** (left sidebar), you should see these tables:

- `user_profiles`
- `skills`
- `experience`
- `projects`
- `education`
- `certifications`
- `resume_snapshots`
- `resumes`

All should have a **🔒 icon** (indicating RLS is enabled).

### Option B: Using Supabase CLI (If Preferred)

```bash
# Install Supabase CLI
npm install -g supabase

# Login
supabase login

# Link to your project
supabase link --project-id <your-project-id>

# Run migrations
supabase migration up
```

---

## Part 3: Get API Keys

1. In Supabase dashboard, go to **Settings** (bottom of left sidebar)
2. Click **API**
3. You'll see:
   - **Project URL**: Save this as `SUPABASE_URL`
   - **Anon public key**: Save this as `SUPABASE_KEY` (for frontend)
   - **Service role key**: Save this as `SUPABASE_SERVICE_ROLE_KEY` (for backend only)

**⚠️ IMPORTANT**: Never commit `SUPABASE_SERVICE_ROLE_KEY` to git. Only use in backend `.env`.

Update your `.env` files:

**Backend (.env)**:

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=eyJhbGc...
SUPABASE_SERVICE_ROLE_KEY=eyJhbGc...
```

**Frontend (.env.local)**:

```
VITE_API_URL=http://localhost:8000/api
```

---

## Part 4: Enable Google OAuth (Authentication)

### Step 1: Create Google OAuth Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create a new project (or use existing):
   - Top-left, click project dropdown
   - Click **"NEW PROJECT"**
   - Name it `CompileCV`
   - Click **"CREATE"**
3. Wait for project to be created, then select it
4. Go to **APIs & Services** → **Credentials** (left sidebar)
5. Click **"+ CREATE CREDENTIALS"** → **"OAuth client ID"**
6. If prompted, click **"Configure Consent Screen"** first:
   - **User Type**: Select "External"
   - **App name**: CompileCV
   - **User support email**: your@email.com
   - **Scopes**: Click "ADD OR REMOVE SCOPES"
     - Add: `openid`, `email`, `profile`
   - **Test users**: Add your email
   - Click **"SAVE AND CONTINUE"** (skip developer contact)
7. Back to Credentials, click **"+ CREATE CREDENTIALS"** → **"OAuth client ID"**
8. **Application type**: Select "Web application"
9. **Name**: CompileCV Web
10. **Authorized redirect URIs**: Add these:
    - `http://localhost:5173` (local dev)
    - `http://localhost:5173/auth/callback` (local dev callback)
    - `https://compilecv.vercel.app/auth/callback` (production - update this later)
11. Click **"CREATE"**
12. You'll see a modal with:
    - **Client ID**: Copy this
    - **Client Secret**: Copy this

Save these securely (don't commit to git):

```
GOOGLE_CLIENT_ID=abc123...
GOOGLE_CLIENT_SECRET=xyz789...
```

### Step 2: Enable Google Provider in Supabase

1. In Supabase dashboard, go to **Authentication** (left sidebar)
2. Click **"Providers"** (if not already visible)
3. Find **Google** in the list
4. Click **"Enable"** (toggle switches to green)
5. Paste your credentials:
   - **Client ID**: (from Google Cloud Console)
   - **Client Secret**: (from Google Cloud Console)
6. Leave **Authorized redirect URIs** as-is (Supabase handles this)
7. Click **"Save"**

### Step 3: Update Frontend Environment

Add to frontend `.env.local`:

```
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_KEY=your-anon-key
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

### Step 4: Update Backend Environment

Add to backend `.env`:

```
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
```

---

## Part 5: Test Authentication (Local Dev)

### Start the stack:

```bash
docker-compose up
```

### Test Google OAuth Flow:

1. Frontend: http://localhost:5173
2. Click **"Login with Google"**
3. You'll be redirected to Google login
4. After login, you should see a redirect back to the app
5. Check browser **DevTools → Application → Local Storage**:
   - Should see keys like `auth.token`, `auth.user`

### Test Database Access:

1. Backend: http://localhost:8000/docs (Swagger)
2. Try calling `/api/profile/{user_id}` with your JWT token in Authorization header
3. Should return 200 OK (empty profile, since we haven't created one yet)

---

## Part 6: Verify RLS Policies

### In Supabase SQL Editor, run this to confirm RLS is enabled:

```sql
-- Check all tables have RLS
SELECT tablename, rowsecurity
FROM pg_tables
WHERE schemaname = 'public'
ORDER BY tablename;
```

You should see:

```
user_profiles       | true
skills              | true
experience          | true
projects            | true
education           | true
certifications      | true
resume_snapshots    | true
resumes             | true
```

### Check policies exist:

```sql
-- List all RLS policies
SELECT policyname, tablename, qual
FROM pg_policies
WHERE schemaname = 'public'
ORDER BY tablename, policyname;
```

You should see policies like:

- `Users can read own experience`
- `Users can insert own experience`
- etc. for every table

---

## Part 7: Update Supabase Config Files

Create `.env` in `backend/` (git-ignored):

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key
SUPABASE_SERVICE_ROLE_KEY=your-service-role-key
NIM_API_KEY=your-nim-key
NIM_MODEL=meta/llama-3.1-70b-instruct
GOOGLE_CLIENT_ID=your-google-client-id
GOOGLE_CLIENT_SECRET=your-google-client-secret
ENVIRONMENT=development
FRONTEND_URL=http://localhost:5173
```

Create `.env.local` in `frontend/` (git-ignored):

```
VITE_API_URL=http://localhost:8000/api
VITE_SUPABASE_URL=https://your-project.supabase.co
VITE_SUPABASE_KEY=your-anon-key
VITE_GOOGLE_CLIENT_ID=your-google-client-id
```

---

## Troubleshooting

### RLS policies blocking all access?

- Check: User is authenticated (token in Authorization header)
- Check: `auth.uid()` in policy matches actual user ID
- Temporarily disable RLS for testing:
  ```sql
  ALTER TABLE public.experience DISABLE ROW LEVEL SECURITY;
  ```
  (Re-enable after testing: `ALTER TABLE ... ENABLE ROW LEVEL SECURITY;`)

### Google OAuth redirect fails?

- Check: Redirect URI in Google Cloud Console matches callback URL
- Check: Redirect URI in Supabase matches Google OAuth
- Check: CORS is enabled in backend (main.py has CORS middleware)

### "Invalid credentials" error?

- Make sure service role key is used in backend `.env`, not anon key
- Make sure anon key is used in frontend, not service role key

### Queries timeout?

- Check: Database is running (`docker-compose ps`)
- Check: Network connection (try `curl http://localhost:54321`)

---

## Next Steps (Phase 2)

Once Phase 1 is complete:

- [ ] Test each backend service in isolation (ai_service, latex_service, pdf_service)
- [ ] Wire services to resume.py router
- [ ] Create integration tests (end-to-end resume generation)

---

**Phase 1 Status**: Ready to move to Phase 2 ✅
