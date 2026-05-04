import React from "react";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const navigate = useNavigate();

  return (
    <div style={{ padding: "2rem", textAlign: "center" }}>
      <h1>CompileCV</h1>
      <p>AI-powered resume builder</p>
      <button onClick={() => navigate("/wizard")}>Start Building</button>
    </div>
  );
}
