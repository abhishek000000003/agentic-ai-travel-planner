import { useState } from "react";
import axios from "axios";

function App() {
  const [message, setMessage] = useState("");
  const [response, setResponse] = useState("");

  const submit = async () => {
    try {
      const res = await axios.post(
        "http://localhost:8000/plan-trip",
        {
          message,
        }
      );

      setResponse(res.data.intent);
    } catch (error) {
      setResponse("Error generating plan");
    }
  };

  return (
    <div
      style={{
        padding: "40px",
        fontFamily: "Arial",
        backgroundColor: "#f5f5f5",
        minHeight: "100vh",
      }}
    >
      <h1
        style={{
          fontSize: "36px",
          marginBottom: "20px",
          color: "#333",
        }}
      >
        Agentic AI Travel Planner
      </h1>

      <textarea
        rows="8"
        cols="60"
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        placeholder="Plan a Goa trip under ₹20,000"
        style={{
          padding: "15px",
          borderRadius: "10px",
          border: "1px solid #ccc",
          width: "100%",
          maxWidth: "700px",
          fontSize: "16px",
        }}
      />

      <br />
      <br />

      <button
        onClick={submit}
        style={{
          backgroundColor: "#007bff",
          color: "white",
          padding: "12px 25px",
          border: "none",
          borderRadius: "8px",
          cursor: "pointer",
          fontSize: "16px",
        }}
      >
        Generate Plan
      </button>

      <div
        style={{
          marginTop: "30px",
          padding: "20px",
          backgroundColor: "white",
          borderRadius: "12px",
          boxShadow: "0px 0px 10px rgba(0,0,0,0.1)",
          whiteSpace: "pre-wrap",
          wordWrap: "break-word",
          lineHeight: "1.8",
          color: "#222",
          maxWidth: "900px",
        }}
      >
        {response}
      </div>
    </div>
  );
}

export default App;