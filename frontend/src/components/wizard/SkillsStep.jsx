import React, { useState } from "react";
import { useResumeStore } from "../../store/resumeStore";

export default function SkillsStep() {
  const { skills, addSkill, removeSkill } = useResumeStore();
  const [skillInput, setSkillInput] = useState("");

  const handleAddSkill = () => {
    if (skillInput.trim()) {
      addSkill(skillInput.trim());
      setSkillInput("");
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === "Enter") {
      handleAddSkill();
    }
  };

  return (
    <div>
      <h3>Add Skills</h3>

      <div style={{ marginBottom: "1rem" }}>
        <label>Skill</label>
        <div style={{ display: "flex", gap: "0.5rem" }}>
          <input
            type="text"
            value={skillInput}
            onChange={(e) => setSkillInput(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="e.g., Python, React, AWS"
          />
          <button
            onClick={handleAddSkill}
            style={{ backgroundColor: "#10b981" }}
          >
            Add
          </button>
        </div>
      </div>

      {skills.length > 0 && (
        <div>
          <h4>Your Skills ({skills.length})</h4>
          <div style={{ display: "flex", flexWrap: "wrap", gap: "0.5rem" }}>
            {skills.map((skill, i) => (
              <div
                key={i}
                style={{
                  backgroundColor: "#dbeafe",
                  padding: "0.5rem 1rem",
                  borderRadius: "4px",
                  display: "flex",
                  alignItems: "center",
                  gap: "0.5rem",
                }}
              >
                {skill}
                <button
                  onClick={() => removeSkill(i)}
                  style={{
                    backgroundColor: "transparent",
                    color: "#ef4444",
                    border: "none",
                    cursor: "pointer",
                    padding: 0,
                    fontSize: "1.2rem",
                  }}
                >
                  ×
                </button>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
