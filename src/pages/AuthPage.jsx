import React, { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import {
  ArrowLeft,
  Eye,
  EyeOff,
  Sparkles
} from "lucide-react";

import { useApp } from "../context/AppContext";
import {
  api,
  DEMO_MODE,
  getDemoUser
} from "../api";

export default function AuthPage({ mode }) {
  const isRegister = mode === "register";

  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [role, setRole] = useState("student");
  const [show, setShow] = useState(false);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  const { setUser } = useApp();
  const navigate = useNavigate();

  async function submit(e) {
    e.preventDefault();

    setError("");
    setLoading(true);

    try {
      let result;

      if (DEMO_MODE) {
        result = getDemoUser(
          role,
          name || (role === "parent" ? "Caregiver" : "Alex")
        );
      } else {
        result = isRegister
          ? await api.register(name, email, password, role)
          : await api.login(email, password, role);
      }

      const user = result.user || result;

      setUser({
        id: user.id || user.user_id || "current-user",
        name:
          user.name ||
          name ||
          email.split("@")[0],
        email: user.email || email,
        role: user.role || role,
        token: result.token
      });

      navigate(
        (user.role || role) === "parent"
          ? "/parent"
          : "/student"
      );
    } catch (err) {
      setError(
        err.message ||
        "Unable to continue. Please try again."
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="auth-page">
      <Link to="/" className="back-home">
        <ArrowLeft size={17} />
        Back to home
      </Link>

      <div className="auth-card">
        <div className="auth-illustration">
          <div className="auth-spark">✦</div>
          <div className="auth-emoji">🌈</div>

          <h2>
            Every little step
            <br />
            is a big achievement.
          </h2>

          <p>
            A safe, friendly place to learn and grow.
          </p>

          <div className="auth-dots">● ● ●</div>
        </div>

        <div className="auth-form-wrap">
          <span className="eyebrow">
            {isRegister
              ? "LET'S GET STARTED"
              : "WELCOME BACK"}
          </span>

          <h1>
            {isRegister
              ? "Create your account"
              : "Welcome back!"}
          </h1>

          <p className="muted">
            {isRegister
              ? "Join BrightSteps and begin your learning journey."
              : "Sign in to continue your learning journey."}
          </p>

          <form onSubmit={submit}>
            {isRegister && (
              <label>
                Your name

                <input
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  placeholder="Enter your name"
                  required
                />
              </label>
            )}

            <label>
              Email address

              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                required
              />
            </label>

            <label>
              Password

              <div className="password-wrap">
                <input
                  type={show ? "text" : "password"}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="Enter password"
                  minLength="4"
                  required
                />

                <button
                  type="button"
                  className="password-toggle"
                  onClick={() => setShow(!show)}
                  aria-label="Toggle password visibility"
                >
                  {show ? (
                    <EyeOff size={18} />
                  ) : (
                    <Eye size={18} />
                  )}
                </button>
              </div>
            </label>

            <label>
              I am a

              <select
                value={role}
                onChange={(e) => setRole(e.target.value)}
              >
                <option value="student">Student</option>
                <option value="parent">
                  Parent / caregiver
                </option>
              </select>
            </label>

            {error && (
              <div className="error-message" role="alert">
                {error}
              </div>
            )}

            <button
              className="btn btn-primary btn-full"
              disabled={loading}
            >
              {loading
                ? "Please wait…"
                : isRegister
                ? "Create account"
                : "Log in"}

              <Sparkles size={17} />
            </button>
          </form>

          <p className="auth-switch">
            {isRegister
              ? "Already have an account?"
              : "New to BrightSteps?"}

            {" "}

            <Link to={isRegister ? "/login" : "/register"}>
              {isRegister
                ? "Log in"
                : "Create an account"}
            </Link>
          </p>

          {DEMO_MODE && (
            <div className="demo-hint">
              Demo mode is on. Any valid email and password will work.
            </div>
          )}
        </div>
      </div>
    </div>
  );
}