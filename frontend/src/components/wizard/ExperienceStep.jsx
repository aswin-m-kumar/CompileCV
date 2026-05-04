import React, { useState } from "react";
import { useResumeStore } from "../../store/resumeStore";
import { apiService } from "../../services/api";

export default function ExperienceStep() {
  const { experience, addExperience, updateExperience, removeExperience } =
    useResumeStore();
  const [formData, setFormData] = useState({
    company: "",
    role: "",
    start_date: "",
    end_date: "",
    description: "",
  });
  const [isLoadingBullets, setIsLoadingBullets] = useState(false);
  const [generatedBullets, setGeneratedBullets] = useState([]);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleGenerateBullets = async () => {
    if (!formData.role || !formData.company || !formData.description) {
      alert("Please fill in role, company, and description first");
      return;
    }

    setIsLoadingBullets(true);
    try {
      const result = await apiService.rewriteBullets(
        formData.role,
        formData.company,
        formData.description,
      );
      setGeneratedBullets(result.bullets || []);
    } catch (err) {
      alert("Error generating bullets: " + err.message);
    }
    setIsLoadingBullets(false);
  };

  const handleAddExperience = () => {
    if (!formData.company || !formData.role) {
      alert("Company and role are required");
      return;
    }

    addExperience({
      ...formData,
      bullets: generatedBullets.length > 0 ? generatedBullets : undefined,
    });

    setFormData({
      company: "",
      role: "",
      start_date: "",
      end_date: "",
      description: "",
    });
    setGeneratedBullets([]);
  };

  return (
    <div>
      <div style={{ marginBottom: "2rem" }}>
        <h3>Add Experience</h3>

        <div style={{ marginBottom: "1rem" }}>
          <label>Company *</label>
          <input
            type="text"
            name="company"
            value={formData.company}
            onChange={handleChange}
            placeholder="TechCorp"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Role *</label>
          <input
            type="text"
            name="role"
            value={formData.role}
            onChange={handleChange}
            placeholder="Senior Engineer"
          />
        </div>

        <div
          style={{
            display: "grid",
            gridTemplateColumns: "1fr 1fr",
            gap: "1rem",
            marginBottom: "1rem",
          }}
        >
          <div>
            <label>Start Date</label>
            <input
              type="month"
              name="start_date"
              value={formData.start_date}
              onChange={handleChange}
            />
          </div>
          <div>
            <label>End Date (leave empty if current)</label>
            <input
              type="month"
              name="end_date"
              value={formData.end_date}
              onChange={handleChange}
            />
          </div>
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Description (raw duties)</label>
          <textarea
            name="description"
            value={formData.description}
            onChange={handleChange}
            placeholder="List your main responsibilities and achievements..."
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
          onClick={handleAddExperience}
          style={{ backgroundColor: "#10b981" }}
        >
          Add Experience
        </button>
      </div>

      {experience.length > 0 && (
        <div>
          <h3>Your Experience</h3>
          {experience.map((exp, i) => (
            <div
              key={i}
              style={{
                padding: "1rem",
                backgroundColor: "#f9fafb",
                marginBottom: "1rem",
                borderRadius: "4px",
              }}
            >
              <strong>{exp.role}</strong> at {exp.company}
              <div style={{ fontSize: "0.9rem", color: "#666" }}>
                {exp.start_date} to {exp.end_date || "Present"}
              </div>
              {exp.bullets && (
                <ul style={{ marginTop: "0.5rem" }}>
                  {exp.bullets.map((bullet, j) => (
                    <li key={j}>{bullet}</li>
                  ))}
                </ul>
              )}
              <button
                onClick={() => removeExperience(i)}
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
