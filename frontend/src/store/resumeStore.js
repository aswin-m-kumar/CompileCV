import { create } from 'zustand'
import { persist } from 'zustand/middleware'

/**
 * Resume Wizard Store - Zustand
 * Persists wizard state to localStorage
 * Multi-step form state management
 */

export const useResumeStore = create(
  persist(
    (set, get) => ({
      // Basic info
      name: '',
      email: '',
      phone: '',
      location: '',
      summary: '',
      summaryDraft: null,
      summaryIsAIDraft: false,

      // Skills
      skills: [],

      // Experience
      experience: [],
      selectedExperienceIndex: null,

      // Projects
      projects: [],
      selectedProjectIndex: null,

      // Education
      education: [],
      selectedEducationIndex: null,

      // UI state
      currentStep: 0,
      isLoading: false,
      error: null,

      // Actions
      setBasicInfo: (info) => set({
        name: info.name || '',
        email: info.email || '',
        phone: info.phone || '',
        location: info.location || '',
        summary: info.summary || '',
      }),

      setSummary: (summary, isDraft = false) => set({
        summary,
        summaryIsAIDraft: isDraft,
        summaryDraft: null,
      }),

      setSummaryDraft: (draft) => set({ summaryDraft: draft }),

      setSkills: (skills) => set({ skills }),
      addSkill: (skill) => set((state) => ({
        skills: [...state.skills, skill],
      })),
      removeSkill: (index) => set((state) => ({
        skills: state.skills.filter((_, i) => i !== index),
      })),

      setExperience: (experience) => set({ experience }),
      addExperience: (job) => set((state) => ({
        experience: [...state.experience, job],
      })),
      updateExperience: (index, job) => set((state) => ({
        experience: state.experience.map((j, i) => i === index ? job : j),
      })),
      removeExperience: (index) => set((state) => ({
        experience: state.experience.filter((_, i) => i !== index),
      })),

      setProjects: (projects) => set({ projects }),
      addProject: (project) => set((state) => ({
        projects: [...state.projects, project],
      })),
      updateProject: (index, project) => set((state) => ({
        projects: state.projects.map((p, i) => i === index ? project : p),
      })),
      removeProject: (index) => set((state) => ({
        projects: state.projects.filter((_, i) => i !== index),
      })),

      setEducation: (education) => set({ education }),
      addEducation: (edu) => set((state) => ({
        education: [...state.education, edu],
      })),
      updateEducation: (index, edu) => set((state) => ({
        education: state.education.map((e, i) => i === index ? edu : e),
      })),
      removeEducation: (index) => set((state) => ({
        education: state.education.filter((_, i) => i !== index),
      })),

      setStep: (step) => set({ currentStep: step }),
      setLoading: (loading) => set({ isLoading: loading }),
      setError: (error) => set({ error }),

      // Get full resume data for API calls
      getResumeData: () => {
        const state = get()
        return {
          name: state.name,
          email: state.email,
          phone: state.phone,
          location: state.location,
          summary: state.summary,
          skills: state.skills,
          experience: state.experience,
          projects: state.projects,
          education: state.education,
          template: 'ats',
        }
      },

      // Clear all state
      reset: () => set({
        name: '',
        email: '',
        phone: '',
        location: '',
        summary: '',
        summaryDraft: null,
        summaryIsAIDraft: false,
        skills: [],
        experience: [],
        selectedExperienceIndex: null,
        projects: [],
        selectedProjectIndex: null,
        education: [],
        selectedEducationIndex: null,
        currentStep: 0,
        isLoading: false,
        error: null,
      }),
    }),
    {
      name: 'compilecv-wizard', // localStorage key
      version: 1,
    }
  )
)
