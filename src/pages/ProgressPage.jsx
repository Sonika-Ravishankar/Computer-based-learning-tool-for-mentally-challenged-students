import React from "react";
import {
  Trophy,
  Star,
  TrendingUp,
  BookOpen
} from "lucide-react";

import { useApp } from "../context/AppContext";

import {
  PageTitle,
  ProgressBar,
  StatCard
} from "../components/UI";

export default function ProgressPage() {
  const { progress } = useApp();

  const items = Object.entries(progress);

  const completed = items.reduce(
    (sum, [, value]) => sum + value.completed,
    0
  );

  const total = items.reduce(
    (sum, [, value]) => sum + value.total,
    0
  );

  const average = Math.round(
    items.reduce((sum, [, value]) => sum + value.score, 0) /
      items.length
  );

  return (
    <>
      <PageTitle
        eyebrow="YOUR ACHIEVEMENTS"
        title="Look how far you've come! 🏆"
        description="Every little step is a big achievement. Keep shining!"
      />

      <div className="stats-grid">
        <StatCard
          icon={Trophy}
          label="Activities completed"
          value={completed}
          note={`Out of ${total} activities`}
          color="lavender"
        />

        <StatCard
          icon={TrendingUp}
          label="Average score"
          value={`${average}%`}
          note="Across all topics"
          color="mint"
        />

        <StatCard
          icon={Star}
          label="Stars earned"
          value={completed * 2 + 3}
          note="Wonderful effort"
          color="peach"
        />
      </div>

      <div className="section-row">
        <div>
          <span className="eyebrow">
            YOUR LEARNING JOURNEY
          </span>

          <h2>Progress by topic</h2>
        </div>
      </div>

      <div className="parent-progress-card">
        {items.map(([key, value], index) => {
          const percentage = Math.round(
            (value.completed / value.total) * 100
          );

          return (
            <div className="topic-progress" key={key}>
              <div className="topic-head">
                <span className="topic-emoji">
                  {["🔤", "🔢", "🎨", "🧸"][index]}
                </span>

                <strong>
                  {key[0].toUpperCase() + key.slice(1)}
                </strong>

                <span>
                  {value.completed}/{value.total}
                </span>
              </div>

              <ProgressBar
                value={percentage}
                color={["purple", "orange", "green", "blue"][index]}
              />

              <small>
                {percentage}% completed · Score: {value.score}%
              </small>
            </div>
          );
        })}
      </div>

      <div className="care-tip">
        <BookOpen size={24} />

        <div>
          <strong>Keep practising!</strong>

          <p>
            Practise a little every day. Learning takes time,
            and you are doing a wonderful job.
          </p>
        </div>
      </div>
    </>
  );
}