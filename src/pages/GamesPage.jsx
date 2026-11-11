import React, { useState } from "react";

import {
  Volume2,
  CheckCircle,
  RefreshCw
} from "lucide-react";

import { useApp } from "../context/AppContext";
import { PageTitle } from "../components/UI";

const games = {
  colours: [
    {
      question: "Find the RED colour",
      answer: "Red",
      options: [
        { name: "Red", color: "#ef4444" },
        { name: "Blue", color: "#3b82f6" },
        { name: "Green", color: "#22c55e" }
      ]
    },
    {
      question: "Find the BLUE colour",
      answer: "Blue",
      options: [
        { name: "Yellow", color: "#eab308" },
        { name: "Blue", color: "#3b82f6" },
        { name: "Pink", color: "#ec4899" }
      ]
    },
    {
      question: "Find the GREEN colour",
      answer: "Green",
      options: [
        { name: "Green", color: "#22c55e" },
        { name: "Orange", color: "#f97316" },
        { name: "Purple", color: "#a855f7" }
      ]
    }
  ],
  objects: [
    {
      question: "Which one is a DOG?",
      answer: "Dog",
      options: [
        { name: "Dog", emoji: "🐶" },
        { name: "Cat", emoji: "🐱" },
        { name: "Bird", emoji: "🐦" }
      ]
    },
    {
      question: "Which one is an APPLE?",
      answer: "Apple",
      options: [
        { name: "Ball", emoji: "⚽" },
        { name: "Apple", emoji: "🍎" },
        { name: "Car", emoji: "🚗" }
      ]
    },
    {
      question: "Which one is a BOOK?",
      answer: "Book",
      options: [
        { name: "Book", emoji: "📚" },
        { name: "Chair", emoji: "🪑" },
        { name: "Cup", emoji: "☕" }
      ]
    }
  ]
};

export default function GamesPage() {
  const [category, setCategory] = useState("colours");
  const [questionIndex, setQuestionIndex] = useState(0);
  const [message, setMessage] = useState("");
  const [score, setScore] = useState(0);
  const [finished, setFinished] = useState(false);

  const { completeActivity, settings } = useApp();

  const questions = games[category];
  const current = questions[questionIndex];

  const speak = (text) => {
    if (
      settings.audio &&
      "speechSynthesis" in window
    ) {
      window.speechSynthesis.cancel();

      const speech = new SpeechSynthesisUtterance(text);
      speech.rate = 0.8;

      window.speechSynthesis.speak(speech);
    }
  };

  const choose = (answer) => {
    if (message || finished) return;

    if (answer === current.answer) {
      setMessage("Correct! Well done! ⭐");
      setScore((s) => s + 1);
      speak("Correct! Well done!");
    } else {
      setMessage("Good try! Try again. 💛");
      speak("Good try. Try again.");
    }
  };

  const nextQuestion = () => {
    if (questionIndex < questions.length - 1) {
      setQuestionIndex((i) => i + 1);
      setMessage("");
    } else {
      setFinished(true);
      completeActivity(category, Math.round(
        (score / questions.length) * 100
      ));
    }
  };

  const resetGame = () => {
    setQuestionIndex(0);
    setMessage("");
    setScore(0);
    setFinished(false);
  };

  return (
    <>
      <PageTitle
        eyebrow="LEARNING GAMES"
        title="Let's play and learn! 🎮"
        description="Choose the correct answer and earn stars."
      />

      <div className="learning-tabs">
        <button
          className={category === "colours" ? "active" : ""}
          onClick={() => {
            setCategory("colours");
            resetGame();
          }}
        >
          🎨 Colours
        </button>

        <button
          className={category === "objects" ? "active" : ""}
          onClick={() => {
            setCategory("objects");
            resetGame();
          }}
        >
          🧸 Objects
        </button>
      </div>

      <div className="game-panel">
        {finished ? (
          <div className="game-finished">
            <div className="game-finished-icon">🏆</div>

            <h2>Great job!</h2>

            <p>
              You scored {score} out of {questions.length}.
            </p>

            <button
              className="btn btn-primary"
              onClick={resetGame}
            >
              <RefreshCw size={17} />
              Play again
            </button>
          </div>
        ) : (
          <>
            <div className="game-topline">
              <span>
                Question {questionIndex + 1} of{" "}
                {questions.length}
              </span>

              <span>⭐ Score: {score}</span>
            </div>

            <div className="game-question">
              <span className="eyebrow">
                LOOK CAREFULLY
              </span>

              <h2>{current.question}</h2>

              <button
                className="audio-question"
                onClick={() => speak(current.question)}
                aria-label="Hear question"
              >
                <Volume2 size={20} />
                Listen
              </button>
            </div>

            <div className="game-options">
              {current.options.map((option) => (
                <button
                  key={option.name}
                  className="game-option"
                  onClick={() => choose(option.name)}
                >
                  {option.color ? (
                    <span
                      className="colour-circle"
                      style={{ background: option.color }}
                    />
                  ) : (
                    <span className="object-emoji">
                      {option.emoji}
                    </span>
                  )}

                  <strong>{option.name}</strong>
                </button>
              ))}
            </div>

            {message && (
              <div className="game-feedback">
                {message}

                {message.startsWith("Correct") && (
                  <CheckCircle size={19} />
                )}
              </div>
            )}

            {message.startsWith("Correct") && (
              <button
                className="btn btn-primary next-question"
                onClick={nextQuestion}
              >
                Next question
              </button>
            )}
          </>
        )}
      </div>
    </>
  );
}