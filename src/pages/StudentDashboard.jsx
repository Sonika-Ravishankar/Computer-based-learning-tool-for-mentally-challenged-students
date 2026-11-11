import React from "react";
import { Link } from "react-router-dom";

import {
  BookOpen,
  Gamepad2,
  Trophy,
  Clock,
  ArrowRight,
  Star
} from "lucide-react";

import { useApp } from "../context/AppContext";

import {
  PageTitle,
  StatCard
} from "../components/UI";

const activities = [
  {
    icon: "🔤",
    name: "Alphabet adventure",
    desc: "Meet letters A to Z",
    to: "/learning",
    color: "lavender",
    tag: "LETTERS"
  },
  {
    icon: "🔢",
    name: "Number garden",
    desc: "Count from 1 to 10",
    to: "/learning",
    color: "peach",
    tag: "NUMBERS"
  },
  {
    icon: "🎨",
    name: "Colour splash",
    desc: "Discover bright colours",
    to: "/games",
    color: "mint",
    tag: "COLOURS"
  },
  {
    icon: "🐶",
    name: "What is it?",
    desc: "Identify everyday objects",
    to: "/games",
    color: "blue",
    tag: "OBJECTS"
  }
];

export default function StudentDashboard() {
  const { user, progress } = useApp();

  const total = Object.values(progress).reduce(
    (a, x) => a + x.completed,
    0
  );

  return (
    <>
      <PageTitle
        eyebrow="STUDENT DASHBOARD"
        title={`Hello, ${user?.name || "friend"}! 👋`}
        description="Ready for a little learning adventure today?"
      />

      <div className="welcome-banner">
        <div>
          <span className="banner-label">
            YOUR DAILY REMINDER
          </span>

          <h2>
            You are learning something new every day!
          </h2>

          <p>
            Take your time, try your best and remember to have fun.
          </p>

          <Link to="/learning" className="btn btn-white">
            Continue learning <ArrowRight size={17} />
          </Link>
        </div>

        <div className="banner-graphic">🌻</div>
        <span className="banner-star">✦</span>
      </div>

      <div className="stats-grid">
        <StatCard
          icon={BookOpen}
          label="Activities completed"
          value={total}
          note="Keep going!"
          color="lavender"
        />

        <StatCard
          icon={Trophy}
          label="Learning stars"
          value={total * 2 + 3}
          note="You are shining"
          color="peach"
        />

        <StatCard
          icon={Clock}
          label="Learning streak"
          value="3 days"
          note="Great consistency"
          color="mint"
        />
      </div>

      <div className="section-row">
        <div>
          <span className="eyebrow">
            PICK YOUR NEXT ACTIVITY
          </span>

          <h2>What shall we learn?</h2>
        </div>

        <Link to="/learning" className="text-link">
          See all <ArrowRight size={16} />
        </Link>
      </div>

      <div className="activity-grid">
        {activities.map((a) => (
          <Link
            to={a.to}
            className="activity-card"
            key={a.name}
          >
            <div className={`activity-art ${a.color}`}>
              <span>{a.icon}</span>
              <small>{a.tag}</small>
            </div>

            <div className="activity-info">
              <h3>{a.name}</h3>
              <p>{a.desc}</p>

              <span className="activity-go">
                Let's go <ArrowRight size={15} />
              </span>
            </div>
          </Link>
        ))}
      </div>

      <div className="encourage-strip">
        <span>⭐</span>

        <div>
          <strong>
            Every try makes you stronger!
          </strong>

          <p>
            Celebrate your effort, not just your score.
          </p>
        </div>

        <Link to="/progress" className="text-link">
          My progress <ArrowRight size={15} />
        </Link>
      </div>
    </>
  );
}
