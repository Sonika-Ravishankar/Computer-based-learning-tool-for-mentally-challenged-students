import React from "react";
import { Link } from "react-router-dom";
import {
  ArrowRight,
  BookOpen,
  Brain,
  Heart,
  Volume2,
  Star
} from "lucide-react";

export default function HomePage() {
  return (
    <div className="landing">
      <header className="landing-nav">
        <Link to="/" className="brand">
          <span className="brand-mark">✦</span>
          BrightSteps
        </Link>

        <nav>
          <a href="#features">Features</a>
          <a href="#about">About</a>
          <Link to="/login" className="nav-login">
            Log in
          </Link>
          <Link to="/register" className="btn btn-primary">
            Get started <ArrowRight size={16} />
          </Link>
        </nav>
      </header>

      <section className="hero">
        <div className="hero-copy">
          <span className="hero-tag">
            <Star size={15} /> EVERY LEARNER CAN SHINE
          </span>

          <h1>
            Learning made <em>simple, joyful</em> and accessible.
          </h1>

          <p>
            A friendly learning space where students can explore
            letters, numbers, colours and everyday objects at
            their own pace.
          </p>

          <div className="hero-actions">
            <Link
              to="/register"
              className="btn btn-primary btn-large"
            >
              Start learning <ArrowRight size={18} />
            </Link>

            <Link
              to="/login"
              className="btn btn-light btn-large"
            >
              I already have an account
            </Link>
          </div>

          <div className="hero-note">
            <span className="mini-avatars">● ● ●</span>
            Made for learners, supported by caregivers
          </div>
        </div>

        <div className="hero-art">
          <div className="art-sun">☀️</div>

          <div className="art-card card-one">
            <span>🔤</span>
            <strong>Letters</strong>
            <small>Learn A to Z</small>
          </div>

          <div className="art-card card-two">
            <span>🔢</span>
            <strong>Numbers</strong>
            <small>Count with joy</small>
          </div>

          <div className="art-card card-three">
            <span>🎨</span>
            <strong>Colours</strong>
            <small>Explore and play</small>
          </div>

          <div className="art-center">
            <div className="rainbow">🌈</div>
            <div className="smile">😊</div>
            <b>YOU CAN DO IT!</b>
          </div>

          <div className="art-sparkle">✦</div>
        </div>
      </section>

      <section id="features" className="features-section">
        <div className="section-heading">
          <span className="eyebrow">
            A LITTLE HELP GOES A LONG WAY
          </span>

          <h2>Everything in one happy place</h2>

          <p>
            Simple activities and helpful tools make learning
            comfortable and fun.
          </p>
        </div>

        <div className="feature-grid">
          <Feature
            icon={BookOpen}
            title="Learn at your pace"
            text="Explore easy lessons with clear instructions and friendly visuals."
            color="lavender"
          />

          <Feature
            icon={Brain}
            title="Play and practise"
            text="Build skills with alphabet, number, colour and object games."
            color="peach"
          />

          <Feature
            icon={Heart}
            title="Caregiver support"
            text="Parents and caregivers can follow progress and celebrate growth."
            color="mint"
          />

          <Feature
            icon={Volume2}
            title="Accessible by design"
            text="Use audio help, larger text, high contrast and simple navigation."
            color="blue"
          />
        </div>
      </section>

      <section id="about" className="landing-bottom">
        <div>
          <span className="eyebrow">
            GROW ONE STEP AT A TIME
          </span>

          <h2>Your journey starts with one click.</h2>

          <p>
            Every completed activity is a reason to celebrate.
          </p>
        </div>

        <Link
          to="/register"
          className="btn btn-primary btn-large"
        >
          Create your free account <ArrowRight size={18} />
        </Link>
      </section>

      <footer className="landing-footer">
        <span className="brand">
          <span className="brand-mark">✦</span>
          BrightSteps
        </span>

        <span>
          Learning with care, confidence and joy.
        </span>
      </footer>
    </div>
  );
}

function Feature({ icon: Icon, title, text, color }) {
  return (
    <div className="feature-card">
      <div className={`feature-icon ${color}`}>
        <Icon size={23} />
      </div>

      <h3>{title}</h3>
      <p>{text}</p>
    </div>
  );
}