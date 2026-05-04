import React, { useState } from "react";
import { useResumeStore } from "../store/resumeStore";
import { apiService } from "../services/api";

export default function Output() {
  const resumeStore = useResumeStore();
  const [latexSource, setLatexSource] = useState("");
  const [pdfUrl, setPdfUrl] = useState(null);
  const [error, setError] = useState(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleGeneratePDF = async () => {
    setIsLoading(true);
    setError(null);

    const resumeData = resumeStore.getResumeData();
    const result = await apiService.generatePDF(resumeData);

    if (result.success) {
      // Create blob URL for download
      const url = URL.createObjectURL(result.data);
      setPdfUrl(url);
    } else {
      // PDF compilation failed - show error and LaTeX
      setError(result.data.error);
      setLatexSource(result.data.latex_source);
    }

    setIsLoading(false);
  };

  return (
    <div style={{ padding: "2rem", maxWidth: "1200px", margin: "0 auto" }}>
      <h1>Resume Output</h1>

      {error && (
        <div
          style={{
            backgroundColor: "#fee",
            padding: "1rem",
            marginBottom: "2rem",
            borderRadius: "4px",
          }}
        >
          <strong>Compilation Error:</strong>
          <pre
            style={{
              marginTop: "0.5rem",
              whiteSpace: "pre-wrap",
              fontSize: "0.9rem",
            }}
          >
            {error}
          </pre>
        </div>
      )}

      {latexSource && (
        <div style={{ marginBottom: "2rem" }}>
          <h3>LaTeX Source</h3>
          <pre
            style={{
              backgroundColor: "#f3f4f6",
              padding: "1rem",
              borderRadius: "4px",
              overflow: "auto",
              maxHeight: "300px",
            }}
          >
            {latexSource}
          </pre>
          <a
            href={`https://www.overleaf.com/docs`}
            target="_blank"
            rel="noopener noreferrer"
          >
            Open in Overleaf for editing
          </a>
        </div>
      )}

      <button onClick={handleGeneratePDF} disabled={isLoading}>
        {isLoading ? "Generating..." : "Generate PDF"}
      </button>

      {pdfUrl && (
        <div style={{ marginTop: "2rem" }}>
          <a href={pdfUrl} download="resume.pdf">
            Download PDF
          </a>
          <embed
            src={pdfUrl}
            type="application/pdf"
            width="100%"
            height="600px"
          />
        </div>
      )}
    </div>
  );
}
