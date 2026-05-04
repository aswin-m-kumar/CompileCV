-- CompileCV Database Schema with RLS Policies
-- Run this in Supabase SQL Editor
-- All tables include Row Level Security (RLS)

-- ============================================================================
-- USER PROFILES TABLE
-- ============================================================================
-- Supabase Auth manages the auth.users table
-- This table stores additional user profile data
CREATE TABLE IF NOT EXISTS public.user_profiles (
    id UUID PRIMARY KEY REFERENCES auth.users(id) ON DELETE CASCADE,
    email TEXT NOT NULL,
    full_name TEXT,
    avatar_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.user_profiles ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own profile"
    ON public.user_profiles FOR SELECT
    USING (auth.uid() = id);

CREATE POLICY "Users can update own profile"
    ON public.user_profiles FOR UPDATE
    USING (auth.uid() = id)
    WITH CHECK (auth.uid() = id);

CREATE POLICY "Users can insert own profile"
    ON public.user_profiles FOR INSERT
    WITH CHECK (auth.uid() = id);

-- ============================================================================
-- SKILLS TABLE
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.skills (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    skill TEXT NOT NULL,
    proficiency TEXT DEFAULT 'intermediate', -- beginner, intermediate, advanced, expert
    category TEXT, -- programming, soft skills, tools, etc.
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id, skill)
);

ALTER TABLE public.skills ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own skills"
    ON public.skills FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own skills"
    ON public.skills FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own skills"
    ON public.skills FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own skills"
    ON public.skills FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- EXPERIENCE TABLE (Job History)
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.experience (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    company TEXT NOT NULL,
    role TEXT NOT NULL,
    description TEXT, -- Raw user input
    bullets TEXT[] DEFAULT '{}', -- AI-generated bullets (JSON array)
    start_date TEXT NOT NULL, -- YYYY-MM format
    end_date TEXT, -- NULL if current role
    is_current BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.experience ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own experience"
    ON public.experience FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own experience"
    ON public.experience FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own experience"
    ON public.experience FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own experience"
    ON public.experience FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- PROJECTS TABLE
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.projects (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    tools TEXT NOT NULL, -- Comma-separated tech stack
    description TEXT, -- Raw user input
    bullets TEXT[] DEFAULT '{}', -- AI-generated bullets (JSON array)
    url TEXT, -- GitHub, demo link, etc.
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.projects ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own projects"
    ON public.projects FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own projects"
    ON public.projects FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own projects"
    ON public.projects FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own projects"
    ON public.projects FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- EDUCATION TABLE
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.education (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    institution TEXT NOT NULL,
    degree TEXT NOT NULL, -- B.S., M.A., etc.
    field TEXT NOT NULL, -- Computer Science, etc.
    graduation_date TEXT, -- YYYY-MM format
    gpa TEXT, -- Optional: "3.8/4.0"
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.education ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own education"
    ON public.education FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own education"
    ON public.education FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own education"
    ON public.education FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own education"
    ON public.education FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- CERTIFICATIONS TABLE
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.certifications (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    name TEXT NOT NULL,
    issuer TEXT NOT NULL,
    issue_date TEXT NOT NULL, -- YYYY-MM format
    expiry_date TEXT, -- NULL if no expiry
    credential_id TEXT, -- For verification
    credential_url TEXT, -- Link to certificate or verification
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.certifications ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own certifications"
    ON public.certifications FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own certifications"
    ON public.certifications FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own certifications"
    ON public.certifications FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own certifications"
    ON public.certifications FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- RESUME SNAPSHOTS TABLE (Versioning)
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.resume_snapshots (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES auth.users(id) ON DELETE CASCADE,
    name TEXT, -- Optional: name this snapshot (e.g., "v1 - Initial Draft")
    latex_content TEXT NOT NULL, -- Full rendered LaTeX
    pdf_binary BYTEA, -- Optional: stored PDF (if small enough)
    template_used TEXT DEFAULT 'ats', -- Which template was used
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.resume_snapshots ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own snapshots"
    ON public.resume_snapshots FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own snapshots"
    ON public.resume_snapshots FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own snapshots"
    ON public.resume_snapshots FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can delete own snapshots"
    ON public.resume_snapshots FOR DELETE
    USING (auth.uid() = user_id);

-- ============================================================================
-- RESUME METADATA TABLE (Current Resume State)
-- ============================================================================
CREATE TABLE IF NOT EXISTS public.resumes (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL UNIQUE REFERENCES auth.users(id) ON DELETE CASCADE,
    name TEXT, -- User's full name
    email TEXT,
    phone TEXT,
    location TEXT,
    summary TEXT, -- Professional summary
    skills_list TEXT[], -- Array of skills
    photo_url TEXT, -- LinkedIn photo or avatar
    linkedin_url TEXT,
    portfolio_url TEXT,
    template_preference TEXT DEFAULT 'ats', -- Preferred template
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

ALTER TABLE public.resumes ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Users can read own resume"
    ON public.resumes FOR SELECT
    USING (auth.uid() = user_id);

CREATE POLICY "Users can insert own resume"
    ON public.resumes FOR INSERT
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Users can update own resume"
    ON public.resumes FOR UPDATE
    USING (auth.uid() = user_id)
    WITH CHECK (auth.uid() = user_id);

-- ============================================================================
-- INDEXES (Performance)
-- ============================================================================
CREATE INDEX IF NOT EXISTS idx_experience_user_id ON public.experience(user_id);
CREATE INDEX IF NOT EXISTS idx_experience_created_at ON public.experience(created_at DESC);

CREATE INDEX IF NOT EXISTS idx_projects_user_id ON public.projects(user_id);
CREATE INDEX IF NOT EXISTS idx_projects_created_at ON public.projects(created_at DESC);

CREATE INDEX IF NOT EXISTS idx_education_user_id ON public.education(user_id);

CREATE INDEX IF NOT EXISTS idx_skills_user_id ON public.skills(user_id);

CREATE INDEX IF NOT EXISTS idx_certifications_user_id ON public.certifications(user_id);

CREATE INDEX IF NOT EXISTS idx_resume_snapshots_user_id ON public.resume_snapshots(user_id);
CREATE INDEX IF NOT EXISTS idx_resume_snapshots_created_at ON public.resume_snapshots(created_at DESC);

-- ============================================================================
-- FUNCTIONS (Automatically Update Timestamps)
-- ============================================================================
CREATE OR REPLACE FUNCTION update_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = CURRENT_TIMESTAMP;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- Apply trigger to all tables with updated_at
CREATE TRIGGER update_user_profiles_updated_at
    BEFORE UPDATE ON public.user_profiles
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_skills_updated_at
    BEFORE UPDATE ON public.skills
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_experience_updated_at
    BEFORE UPDATE ON public.experience
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_projects_updated_at
    BEFORE UPDATE ON public.projects
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_education_updated_at
    BEFORE UPDATE ON public.education
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_certifications_updated_at
    BEFORE UPDATE ON public.certifications
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_resume_snapshots_updated_at
    BEFORE UPDATE ON public.resume_snapshots
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

CREATE TRIGGER update_resumes_updated_at
    BEFORE UPDATE ON public.resumes
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at();

-- ============================================================================
-- VERIFICATION SCRIPT
-- ============================================================================
-- Run these queries to verify RLS is enabled:
-- SELECT schemaname, tablename FROM pg_tables WHERE schemaname = 'public';
-- SELECT tablename FROM pg_tables WHERE schemaname = 'public' AND rowsecurity = TRUE;
-- SELECT policyname, tablename FROM pg_policies WHERE schemaname = 'public';
