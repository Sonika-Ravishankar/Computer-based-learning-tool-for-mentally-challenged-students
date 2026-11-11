import React from "react";
import { Link } from "react-router-dom";

import {
  TrendingUp,
  Award,
  BookOpen,
  ArrowRight,
  Heart
} from "lucide-react";

import { useApp } from "../context/AppContext";

import {
  PageTitle,
  ProgressBar,
  StatCard
} from "../components/UI";

export default function ParentDashboard() {
  const { progress } = useApp();

  const items = Object.entries(progress);

  const completed = items.reduce(
    (s, [, v]) => s + v.completed,
    0
  );

  const total = items.reduce(
    (s, [, v]) => s + v.total,
    0
  );

  const average = Math.round(
    items.reduce((s, [, v]) => s + v.score, 0) /
    items.length
  );

  return (
    <>
      <PageTitle
        eyebrow="PARENT / CAREGIVER SPACE"
        title="Welcome, caregiver 💛"
        description="A quick look at your learner's activities and achievements."
      />

      <div className="parent-welcome">
        <div>
          <span className="banner-label">
            LEARNING PARTNER
          </span>

          <h2>
            Encourage progress, one step at a time.
          </h2>

          <p>
            Your support helps every small achievement
            become a big milestone.
          </p>
        </div>

        <div className="parent-heart">
          <Heart size={48} />
        </div>
      </div>

      <div className="stats-grid">
        <StatCard
          icon={BookOpen}
          label="Activities completed"
          value={completed}
          note={`Out of ${total} activities`}
          color="lavender"
        />

        <StatCard
          icon={TrendingUp}
          label="Average activity score"
          value={`${average}%`}
          note="Across learning topics"
          color="mint"
        />

        <StatCard
          icon={Award}
          label="Learning milestones"
          value={completed}
          note="Celebrate each one"
          color="peach"
        />
      </div>

      <div className="section-row">
        <div>
          <span className="eyebrow">
            LEARNING OVERVIEW
          </span>

          <h2>Topic progress</h2>
        </div>

        <Link to="/progress" className="text-link">
          Full report <ArrowRight size={16} />
        </Link>
      </div>

      <div className="parent-progress-card">
        {items.map(([key, val], i) => (
          <div className="topic-progress" key={key}>
            <div className="topic-head">
              <span className="topic-emoji">
                {["🔤", "🔢", "🎨", "🧸"][i]}
              </span>

              <strong>
                {key[0].toUpperCase() + key.slice(1)}
              </strong>

              <span>
                {val.completed}/{val.total} completed
              </span>
            </div>

            <ProgressBar
              value={(val.completed / val.total) * 100}
              color={["purple", "orange", "green", "blue"][i]}
            />

            <small>
              Recent practice score: {val.score}%
            </small>
          </div>
        ))}
      </div>

      <div className="care-tip">
        <span>💡</span>

        <div>
          <strong>A helpful tip</strong>

          <p>
            Keep practice sessions short, positive and comfortable.
            Praise effort and let the learner take breaks.
          </p>
        </div>
      </div>
    </>
  );
}