/**
 * API Service - centralized fetch calls
 * All backend communication in one place
 */

const API_BASE = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

export const apiService = {
  // Auth endpoints
  async login(email, password) {
    const response = await fetch(`${API_BASE}/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    return response.json();
  },

  async logout() {
    const response = await fetch(`${API_BASE}/auth/logout`, {
      method: "POST",
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
    });
    return response.json();
  },

  // Resume endpoints
  async rewriteBullets(role, company, rawDescription) {
    const response = await fetch(`${API_BASE}/resume/rewrite-bullets`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ role, company, raw_description: rawDescription }),
    });
    return response.json();
  },

  async rewriteProject(title, tools, rawDescription) {
    const response = await fetch(`${API_BASE}/resume/rewrite-project`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ title, tools, raw_description: rawDescription }),
    });
    return response.json();
  },

  async draftSummary(name, roleOrDegree, topSkills, highlights, goal) {
    const response = await fetch(`${API_BASE}/resume/draft-summary`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        name,
        role_or_degree: roleOrDegree,
        top_skills: topSkills,
        highlights,
        goal,
      }),
    });
    return response.json();
  },

  async generatePDF(resumeData, includeSnapshot = true) {
    const response = await fetch(`${API_BASE}/resume/generate-pdf`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        resume_data: resumeData,
        include_snapshot: includeSnapshot,
      }),
    });
    // Check if response is PDF or error JSON
    const contentType = response.headers.get("content-type");
    if (contentType?.includes("application/pdf")) {
      return { success: true, data: await response.blob() };
    } else {
      return { success: false, data: await response.json() };
    }
  },

  // Profile endpoints
  async getProfile(userId) {
    const response = await fetch(`${API_BASE}/profile/${userId}`, {
      headers: { Authorization: `Bearer ${localStorage.getItem("token")}` },
    });
    return response.json();
  },

  async saveProfile(userId, resumeData) {
    const response = await fetch(`${API_BASE}/profile/${userId}`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${localStorage.getItem("token")}`,
      },
      body: JSON.stringify(resumeData),
    });
    return response.json();
  },
};
