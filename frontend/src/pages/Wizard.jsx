import React, { useState } from "react";
import { useResumeStore } from "../store/resumeStore";
import BasicInfoStep from "../components/wizard/BasicInfoStep";
import ExperienceStep from "../components/wizard/ExperienceStep";
import ProjectsStep from "../components/wizard/ProjectsStep";
import EducationStep from "../components/wizard/EducationStep";
import SkillsStep from "../components/wizard/SkillsStep";
import SummaryStep from "../components/wizard/SummaryStep";

const steps = [
  { id: 0, title: "Basic Info", component: BasicInfoStep },
  { id: 1, title: "Experience", component: ExperienceStep },
  { id: 2, title: "Projects", component: ProjectsStep },
  { id: 3, title: "Education", component: EducationStep },
  { id: 4, title: "Skills", component: SkillsStep },
  { id: 5, title: "Summary", component: SummaryStep },
];

export default function Wizard() {
  const { currentStep, setStep } = useResumeStore();
  const StepComponent = steps[currentStep].component;

  const handleNext = () => {
    if (currentStep < steps.length - 1) {
      setStep(currentStep + 1);
    }
  };

  const handlePrev = () => {
    if (currentStep > 0) {
      setStep(currentStep - 1);
    }
  };

  const handleComplete = () => {
    // Navigate to output page
    window.location.href = "/output";
  };

  return (
    <div style={{ padding: "2rem", maxWidth: "800px", margin: "0 auto" }}>
      <div style={{ marginBottom: "2rem" }}>
        <h1>{steps[currentStep].title}</h1>
        <div style={{ fontSize: "0.9rem", color: "#666" }}>
          Step {currentStep + 1} of {steps.length}
        </div>
      </div>

      <StepComponent />

      <div
        style={{
          marginTop: "2rem",
          display: "flex",
          gap: "1rem",
          justifyContent: "space-between",
        }}
      >
        <button
          onClick={handlePrev}
          disabled={currentStep === 0}
          style={{ opacity: currentStep === 0 ? 0.5 : 1 }}
        >
          Previous
        </button>
        {currentStep < steps.length - 1 ? (
          <button onClick={handleNext}>Next</button>
        ) : (
          <button
            onClick={handleComplete}
            style={{ backgroundColor: "#10b981" }}
          >
            Complete & View Output
          </button>
        )}
      </div>
    </div>
  );
}
