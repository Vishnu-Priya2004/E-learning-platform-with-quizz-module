import React, { useEffect, useState } from "react";

function Analytics() {
  const [results, setResults] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/analytics/")
      .then(res => res.json())
      .then(data => setResults(data));
  }, []);

  return (
    <div>
      <h2>📊 Result Analytics Dashboard</h2>

      <table border="1" cellPadding="10">
        <thead>
          <tr>
            <th>Student</th>
            <th>Quiz</th>
            <th>Score</th>
            <th>Total</th>
            <th>Percentage</th>
            <th>Status</th>
          </tr>
        </thead>

        <tbody>
          {results.map((r, index) => (
            <tr key={index}>
              <td>{r.student}</td>
              <td>{r.quiz}</td>
              <td>{r.score}</td>
              <td>{r.total}</td>
              <td>{r.percentage.toFixed(2)}%</td>
              <td>
                {r.percentage >= 50 ? "✅ Pass" : "❌ Fail"}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default Analytics;
