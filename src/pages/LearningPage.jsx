import React, { useState } from "react";

import {
  Volume2,
  CheckCircle,
  ArrowRight,
  Star
} from "lucide-react";

import { useApp } from "../context/AppContext";
import { PageTitle } from "../components/UI";

const letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".split("");

const numbers = [
  "1", "2", "3", "4", "5",
  "6", "7", "8", "9", "10"
];

export default function LearningPage() {
  const [tab, setTab] = useState("alphabets");
  const [selected, setSelected] = useState(null);
  const [completed, setCompleted] = useState(false);

  const { settings, completeActivity } = useApp();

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

  const finish = () => {
    if (completed) return;

    completeActivity(tab, 100);
    setCompleted(true);
  };

  const items =
    tab === "alphabets" ? letters : numbers;

  return (
    <>
      <PageTitle
        eyebrow="INTERACTIVE LEARNING"
        title="Let's learn together! 🌟"
        description="Choose a topic, explore and practise at your own pace."
      />

      <div className="learning-tabs">
        <button
          className={tab === "alphabets" ? "active" : ""}
          onClick={() => {
            setTab("alphabets");
            setSelected(null);
            setCompleted(false);
          }}
        >
          🔤 Alphabets
        </button>

        <button
          className={tab === "numbers" ? "active" : ""}
          onClick={() => {
            setTab("numbers");
            setSelected(null);
            setCompleted(false);
          }}
        >
          🔢 Numbers
        </button>
      </div>

      <div className="learning-panel">
        <div className="learning-intro">
          <span className="eyebrow">
            {tab === "alphabets"
              ? "LETTER EXPLORER"
              : "NUMBER EXPLORER"}
          </span>

          <h2>
            {tab === "alphabets"
              ? "Let's meet the letters!"
              : "Let's count together!"}
          </h2>

          <p>
            Click any card to hear its name.
          </p>
        </div>

        <div className="learning-grid">
          {items.map((item, index) => (
            <button
              key={item}
              className={`learning-tile ${
                selected === item ? "selected" : ""
              }`}
              onClick={() => {
                setSelected(item);

                speak(
                  tab === "alphabets"
                    ? `Letter ${item}`
                    : item
                );
              }}
            >
              <strong>{item}</strong>

              <small>
                {tab === "alphabets"
                  ? `Letter ${item}`
                  : `Number ${item}`}
              </small>

              <Volume2 size={17} />
            </button>
          ))}
        </div>

        {selected && (
          <div className="selected-learning">
            <div className="selected-letter">
              {selected}
            </div>

            <div>
              <h3>Well done! 👏</h3>

              <p>
                You selected{" "}
                {tab === "alphabets"
                  ? `the letter ${selected}`
                  : `number ${selected}`}.
              </p>

              <button
                className="btn btn-primary"
                onClick={() => speak(selected)}
              >
                <Volume2 size={17} />
                Listen again
              </button>
            </div>
          </div>
        )}

        <div className="learning-footer">
          <div>
            <Star size={19} />
            Every practice makes you better!
          </div>

          <button
            className="btn btn-primary"
            onClick={finish}
            disabled={completed}
          >
            {completed ? (
              <>
                Completed <CheckCircle size={17} />
              </>
            ) : (
              <>
                Finish activity <ArrowRight size={17} />
              </>
            )}
          </button>
        </div>
      </div>
    </>
  );
}