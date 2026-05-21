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
        return "#22c55e";

      case "UNCERTAIN":
        return "#facc15";

      case "LIKELY FALSE":
        return "#ef4444";

      default:
        return "#9ca3af";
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

          {/* AI ANSWER */}
          <div
            style={{
              background: "#1c1c1c",
              padding: "20px",
              borderRadius: "16px",
              marginBottom: "20px",
            }}
          >
            <h2>AI Answer</h2>

            <p>{result.answer}</p>
          </div>

          {/* HALLUCINATION SCORE */}
          <div
            style={{
              background: "#1c1c1c",
              padding: "20px",
              borderRadius: "16px",
              marginBottom: "20px",
            }}
          >
            <h2>Hallucination Score</h2>

            <p
              style={{
                fontSize: "42px",
                fontWeight: "bold",
                color:
                  result.hallucination_score < 30
                    ? "#22c55e"
                    : result.hallucination_score < 60
                    ? "#facc15"
                    : "#ef4444",
              }}
            >
              {result.hallucination_score || 0}%
            </p>
          </div>

          {/* VERIFICATION RESULTS */}
          <h2
            style={{
              marginTop: "30px",
              fontSize: "28px",
            }}
          >
            Verification Results
          </h2>

          {result.results.map((item, index) => (

            <div
              key={index}
              style={{
                background: "#1c1c1c",
                padding: "24px",
                borderRadius: "18px",
                marginTop: "24px",
                border: "1px solid #2a2a2a",
              }}
            >

              {/* STATUS */}
              <div
                style={{
                  display: "inline-block",
                  padding: "8px 16px",
                  borderRadius: "999px",
                  background:
                    item.verification.status === "VERIFIED"
                      ? "rgba(34,197,94,0.15)"
                      : item.verification.status === "UNCERTAIN"
                      ? "rgba(250,204,21,0.15)"
                      : "rgba(239,68,68,0.15)",
                  marginBottom: "18px",
                }}
              >
                <span
                  style={{
                    color: getStatusColor(
                      item.verification.status
                    ),
                    fontWeight: "bold",
                  }}
                >
                  {item.verification.status}
                </span>
              </div>

              {/* CLAIM */}
              <h3 style={{ color: "#60a5fa" }}>
                Claim
              </h3>

              <p>{item.claim}</p>

              {/* CONFIDENCE */}
              <h3
                style={{
                  color: "#c084fc",
                  marginTop: "16px",
                }}
              >
                Confidence
              </h3>

              <p>
                {(
                  item.verification.confidence * 100
                ).toFixed(2)}
                %
              </p>

              {/* REASON */}
              <h3
                style={{
                  color: "#facc15",
                  marginTop: "16px",
                }}
              >
                Reason
              </h3>

              <p>
                {item.verification.reason}
              </p>

              {/* EVIDENCE */}
              <div
                style={{
                  background: "#111",
                  padding: "18px",
                  borderRadius: "14px",
                  marginTop: "20px",
                }}
              >

                <h3 style={{ color: "#4ade80" }}>
                  Supporting Evidence
                </h3>

                <p
                  style={{
                    color: "#cfcfcf",
                    lineHeight: "1.8",
                  }}
                >
                  {
                    Array.isArray(item.evidence)
                      ? item.evidence.join(" ")
                      : item.evidence
                  }
                </p>

              </div>

            </div>

          ))}

        </div>

      )}

    </div>
  );
}