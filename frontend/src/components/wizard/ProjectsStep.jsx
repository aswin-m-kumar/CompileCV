import React, { useState } from "react";
import { useResumeStore } from "../../store/resumeStore";
import { apiService } from "../../services/api";

export default function ProjectsStep() {
  const { projects, addProject, removeProject } = useResumeStore();
  const [formData, setFormData] = useState({
    title: "",
    tools: "",
    description: "",
  });
  const [isLoadingBullets, setIsLoadingBullets] = useState(false);
  const [generatedBullets, setGeneratedBullets] = useState([]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleGenerateBullets = async () => {
    if (!formData.title || !formData.tools || !formData.description) {
      alert("Please fill in title, tech stack, and description first");
      return;
    }

    setIsLoadingBullets(true);
    try {
      const result = await apiService.rewriteProject(
        formData.title,
        formData.tools,
        formData.description,
      );
      setGeneratedBullets(result.bullets || []);
    } catch (err) {
      alert("Error generating bullets: " + err.message);
    }
    setIsLoadingBullets(false);
  };

  const handleAddProject = () => {
    if (!formData.title || !formData.tools) {
      alert("Title and tech stack are required");
      return;
    }

    addProject({
      ...formData,
      bullets: generatedBullets.length > 0 ? generatedBullets : undefined,
    });

    setFormData({
      title: "",
      tools: "",
      description: "",
    });
    setGeneratedBullets([]);
  };

  return (
    <div>
      <div style={{ marginBottom: "2rem" }}>
        <h3>Add Project</h3>

        <div style={{ marginBottom: "1rem" }}>
          <label>Project Title *</label>
          <input
            type="text"
            name="title"
            value={formData.title}
            onChange={handleChange}
            placeholder="CLI Data Tool"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Tech Stack *</label>
          <input
            type="text"
            name="tools"
            value={formData.tools}
            onChange={handleChange}
            placeholder="Python, FastAPI, PostgreSQL"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Description</label>
          <textarea
            name="description"
            value={formData.description}
            onChange={handleChange}
            placeholder="What did you build? Why? What was the outcome?"
            rows={4}
          />
        </div>

        <button
          onClick={handleGenerateBullets}
          disabled={isLoadingBullets}
          style={{ marginBottom: "1rem", backgroundColor: "#8b5cf6" }}
        >
          {isLoadingBullets ? "Generating..." : "AI Rewrite to Bullets"}
        </button>

        {generatedBullets.length > 0 && (
          <div
            style={{
              backgroundColor: "#f0fdf4",
              padding: "1rem",
              marginBottom: "1rem",
              borderRadius: "4px",
            }}
          >
            <strong>AI Generated Bullets:</strong>
            <ul style={{ marginTop: "0.5rem" }}>
              {generatedBullets.map((bullet, i) => (
                <li key={i}>{bullet}</li>
              ))}
            </ul>
          </div>
        )}

        <button
          onClick={handleAddProject}
          style={{ backgroundColor: "#10b981" }}
        >
          Add Project
        </button>
      </div>

      {projects.length > 0 && (
        <div>
          <h3>Your Projects</h3>
          {projects.map((proj, i) => (
            <div
              key={i}
              style={{
                padding: "1rem",
                backgroundColor: "#f9fafb",
                marginBottom: "1rem",
                borderRadius: "4px",
              }}
            >
              <strong>{proj.title}</strong>
              <div style={{ fontSize: "0.9rem", color: "#666" }}>
                {proj.tools}
              </div>
              {proj.bullets && (
                <ul style={{ marginTop: "0.5rem" }}>
                  {proj.bullets.map((bullet, j) => (
                    <li key={j}>{bullet}</li>
                  ))}
                </ul>
              )}
              <button
                onClick={() => removeProject(i)}
                style={{
                  marginTop: "0.5rem",
                  backgroundColor: "#ef4444",
                  color: "white",
                  padding: "0.5rem",
                }}
              >
                Remove
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}
