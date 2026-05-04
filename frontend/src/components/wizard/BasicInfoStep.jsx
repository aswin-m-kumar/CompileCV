import React from "react";
import { useResumeStore } from "../../store/resumeStore";

export default function BasicInfoStep() {
  const { name, email, phone, location, summary, setBasicInfo } =
    useResumeStore();

  const handleChange = (field, value) => {
    setBasicInfo({
      name: field === "name" ? value : name,
      email: field === "email" ? value : email,
      phone: field === "phone" ? value : phone,
      location: field === "location" ? value : location,
      summary: field === "summary" ? value : summary,
    });
  };

  return (
    <div>
      <div style={{ marginBottom: "1rem" }}>
        <label>Full Name *</label>
        <input
          type="text"
          value={name}
          onChange={(e) => handleChange("name", e.target.value)}
          placeholder="John Doe"
          required
        />
      </div>

      <div style={{ marginBottom: "1rem" }}>
        <label>Email *</label>
        <input
          type="email"
          value={email}
          onChange={(e) => handleChange("email", e.target.value)}
          placeholder="john@example.com"
          required
        />
      </div>

      <div style={{ marginBottom: "1rem" }}>
        <label>Phone</label>
        <input
          type="tel"
          value={phone}
          onChange={(e) => handleChange("phone", e.target.value)}
          placeholder="+1 (555) 123-4567"
        />
      </div>

      <div style={{ marginBottom: "1rem" }}>
        <label>Location</label>
        <input
          type="text"
          value={location}
          onChange={(e) => handleChange("location", e.target.value)}
          placeholder="San Francisco, CA"
        />
      </div>

      <div style={{ marginBottom: "1rem" }}>
        <label>Professional Summary</label>
        <textarea
          value={summary}
          onChange={(e) => handleChange("summary", e.target.value)}
          placeholder="Brief overview of your career..."
          rows={4}
        />
      </div>
    </div>
  );
}
