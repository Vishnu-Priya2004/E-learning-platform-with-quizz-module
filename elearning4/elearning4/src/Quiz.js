import React, { useEffect, useState } from "react";

function Quiz() {
  const [quiz, setQuiz] = useState([]);
  const [answers, setAnswers] = useState([]);
  const [timeLeft, setTimeLeft] = useState(0);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/quizzes/")
      .then(res => res.json())
      .then(data => {
        setQuiz(data);
        setTimeLeft(data[0].time_limit * 60); // convert minutes to seconds
      });
  }, []);

  // TIMER LOGIC
  useEffect(() => {
    if (timeLeft <= 0) {
      submitQuiz();
      return;
    }

    const timer = setInterval(() => {
      setTimeLeft(prev => prev - 1);
    }, 1000);

    return () => clearInterval(timer);
  }, [timeLeft]);

  const handleSelect = (optionId) => {
    setAnswers([...answers, optionId]);
  };

  const submitQuiz = () => {
    fetch("http://127.0.0.1:8000/api/submit/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ answers })
    })
      .then(res => res.json())
      .then(data => {
        alert("Time Over! Your Score: " + data.score);
      });
  };

  return (
    <div>
      <h2>⏱ Time Left: {Math.floor(timeLeft / 60)}:{timeLeft % 60}</h2>

      {quiz.map(q => (
        <div key={q.id}>
          <h1>{q.title}</h1>

          {q.questions.map(question => (
            <div key={question.id}>
              <p>{question.question_text}</p>

              {question.options.map(option => (
                <label key={option.id}>
                  <input
                    type="radio"
                    name={question.id}
                    onChange={() => handleSelect(option.id)}
                  />
                  {option.option_text}
                </label>
              ))}
            </div>
          ))}
        </div>
      ))}

      <button onClick={submitQuiz}>Submit</button>
    </div>
  );
}

export default Quiz;