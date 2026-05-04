import React, { useState } from "react";
import { useResumeStore } from "../../store/resumeStore";

export default function EducationStep() {
  const { education, addEducation, removeEducation } = useResumeStore();
  const [formData, setFormData] = useState({
    institution: "",
    degree: "",
    field: "",
    graduation_date: "",
  });

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleAdd = () => {
    if (!formData.institution || !formData.degree || !formData.field) {
      alert("Institution, degree, and field are required");
      return;
    }

    addEducation(formData);
    setFormData({
      institution: "",
      degree: "",
      field: "",
      graduation_date: "",
    });
  };

  return (
    <div>
      <div style={{ marginBottom: "2rem" }}>
        <h3>Add Education</h3>

        <div style={{ marginBottom: "1rem" }}>
          <label>Institution *</label>
          <input
            type="text"
            name="institution"
            value={formData.institution}
            onChange={handleChange}
            placeholder="University of California, Berkeley"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Degree *</label>
          <input
            type="text"
            name="degree"
            value={formData.degree}
            onChange={handleChange}
            placeholder="Bachelor of Science"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Field of Study *</label>
          <input
            type="text"
            name="field"
            value={formData.field}
            onChange={handleChange}
            placeholder="Computer Science"
          />
        </div>

        <div style={{ marginBottom: "1rem" }}>
          <label>Graduation Date</label>
          <input
            type="month"
            name="graduation_date"
            value={formData.graduation_date}
            onChange={handleChange}
          />
        </div>

        <button onClick={handleAdd} style={{ backgroundColor: "#10b981" }}>
          Add Education
        </button>
      </div>

      {education.length > 0 && (
        <div>
          <h3>Your Education</h3>
          {education.map((edu, i) => (
            <div
              key={i}
              style={{
                padding: "1rem",
                backgroundColor: "#f9fafb",
                marginBottom: "1rem",
                borderRadius: "4px",
              }}
            >
              <strong>{edu.institution}</strong>
              <div>
                {edu.degree} in {edu.field}
              </div>
              {edu.graduation_date && (
                <div style={{ fontSize: "0.9rem", color: "#666" }}>
                  Graduated: {edu.graduation_date}
                </div>
              )}
              <button
                onClick={() => removeEducation(i)}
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
