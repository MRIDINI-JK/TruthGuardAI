import { useState } from "react";
import axios from "axios";

export default function App() {

  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleSubmit = async () => {

    if (!question.trim()) return;

    setLoading(true);
    setError("");

    try {

      const response = await axios.post(
        "http://127.0.0.1:8000/ask",
        {
          question,
        }
      );

      setResult(response.data);

    } catch (err) {

      console.error(err);

      setError("Failed to connect to backend.");

    }

    setLoading(false);
  };

  const getStatusColor = (status) => {

    switch (status) {

      case "VERIFIED":
        return "green";

      case "UNCERTAIN":
        return "orange";

      case "LIKELY FALSE":
        return "red";

      default:
        return "gray";
    }
  };

  return (

    <div
      style={{
        minHeight: "100vh",
        background: "#0f0f0f",
        color: "white",
        padding: "40px",
        fontFamily: "Arial",
      }}
    >

      <h1 style={{ fontSize: "42px" }}>
         TruthGuard AI
      </h1>

      <p style={{ color: "#aaa" }}>
        AI Hallucination Detection System
      </p>

      <textarea
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask anything..."
        style={{
          width: "100%",
          height: "120px",
          marginTop: "20px",
          padding: "20px",
          borderRadius: "12px",
          background: "#1c1c1c",
          color: "white",
          border: "1px solid #333",
          fontSize: "16px",
        }}
      />

      <button
        onClick={handleSubmit}
        style={{
          marginTop: "20px",
          padding: "14px 28px",
          borderRadius: "12px",
          border: "none",
          background: "white",
          color: "black",
          fontWeight: "bold",
          cursor: "pointer",
        }}
      >
        {loading ? "Analyzing..." : "Verify"}
      </button>

      {error && (
        <p style={{ color: "red", marginTop: "20px" }}>
          {error}
        </p>
      )}

      {result && (

        <div style={{ marginTop: "40px" }}>

          <div
            style={{
              background: "#1c1c1c",
              padding: "20px",
              borderRadius: "16px",
              marginBottom: "20px",
            }}
          >
            <h2> AI Answer</h2>

            <p>{result.answer}</p>
          </div>

          <div
            style={{
              background: "#1c1c1c",
              padding: "20px",
              borderRadius: "16px",
              marginBottom: "20px",
            }}
          >
            <h2> Hallucination Score</h2>

            <p>
              {result.hallucination_score || 0}%
            </p>
          </div>

          <h2>🔍 Verification Results</h2>

          {result.results.map((item, index) => (

            <div
              key={index}
              style={{
                background: "#1c1c1c",
                padding: "20px",
                borderRadius: "16px",
                marginTop: "20px",
              }}
            >

              <h3
                style={{
                  color: getStatusColor(
                    item.verification.status
                  ),
                }}
              >
                {item.verification.status}
              </h3>

              <p>
                <strong>Claim:</strong>
                {" "}
                {item.claim}
              </p>

              <p>
                <strong>Confidence:</strong>
                {" "}
                {item.verification.confidence}
              </p>

              <p>
                <strong>Evidence:</strong>
                {" "}
                {
                  Array.isArray(item.evidence)
                    ? item.evidence.join(" ")
                    : item.evidence
                }
              </p>

            </div>

          ))}

        </div>

      )}

    </div>
  );
}