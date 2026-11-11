import React, { useState } from "react";
import {
  Navigate,
  Route,
  Routes,
  useLocation
} from "react-router-dom";

import {
  BookOpen,
  LayoutDashboard,
  Gamepad2,
  TrendingUp,
  Settings,
  LogOut,
  Menu,
  X
} from "lucide-react";

import { useApp } from "./context/AppContext";

import HomePage from "./pages/HomePage";
import AuthPage from "./pages/AuthPage";
import StudentDashboard from "./pages/StudentDashboard";
import ParentDashboard from "./pages/ParentDashboard";
import LearningPage from "./pages/LearningPage";
import GamesPage from "./pages/GamesPage";
import ProgressPage from "./pages/ProgressPage";
import SettingsPage from "./pages/SettingsPage";

function Protected({ children, role }) {
  const { user } = useApp();

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  if (role && user.role !== role) {
    return (
      <Navigate
        to={user.role === "parent" ? "/parent" : "/student"}
        replace
      />
    );
  }

  return children;
}

function Shell({ children }) {
  const { user, setUser, settings } = useApp();

  const [open, setOpen] = useState(false);
  const location = useLocation();

  const links =
    user?.role === "parent"
      ? [
          {
            to: "/parent",
            label: "Overview",
            icon: LayoutDashboard
          },
          {
            to: "/progress",
            label: "Student progress",
            icon: TrendingUp
          },
          {
            to: "/settings",
            label: "Accessibility",
            icon: Settings
          }
        ]
      : [
          {
            to: "/student",
            label: "My dashboard",
            icon: LayoutDashboard
          },
          {
            to: "/learning",
            label: "Learn",
            icon: BookOpen
          },
          {
            to: "/games",
            label: "Learning games",
            icon: Gamepad2
          },
          {
            to: "/progress",
            label: "My progress",
            icon: TrendingUp
          },
          {
            to: "/settings",
            label: "Accessibility",
            icon: Settings
          }
        ];

  const logout = () => {
    setUser(null);
    window.location.href = "/";
  };

  return (
    <div
      className={`app-shell ${
        settings.contrast ? "high-contrast" : ""
      } font-${settings.font} ${
        settings.simple ? "simple-mode" : ""
      }`}
    >
      <aside
        className={`sidebar ${
          open ? "sidebar-open" : ""
        }`}
      >
        <div className="brand">
          <span className="brand-mark">✦</span>
          <span>BrightSteps</span>

          <button
            className="icon-button close-menu"
            onClick={() => setOpen(false)}
            aria-label="Close menu"
          >
            <X />
          </button>
        </div>

        <div className="profile-mini">
          <div className="avatar">
            {(user?.name || "S")
              .slice(0, 1)
              .toUpperCase()}
          </div>

          <div>
            <strong>{user?.name}</strong>
            <small>
              {user?.role === "parent"
                ? "Parent / caregiver"
                : "Student learner"}
            </small>
          </div>
        </div>

        <nav aria-label="Main navigation">
          {links.map(({ to, label, icon: Icon }) => (
            <a
              key={to}
              href={to}
              onClick={(e) => {
                e.preventDefault();
                window.history.pushState({}, "", to);
                window.dispatchEvent(
                  new PopStateEvent("popstate")
                );
                setOpen(false);
              }}
              className={`nav-link ${
                location.pathname === to ? "active" : ""
              }`}
            >
              <Icon size={19} />
              <span>{label}</span>
            </a>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <button
            className="nav-link logout-button"
            onClick={logout}
          >
            <LogOut size={19} />
            <span>Log out</span>
          </button>

          <p>Small steps. Big progress.</p>
        </div>
      </aside>

      {open && (
        <button
          className="mobile-scrim"
          onClick={() => setOpen(false)}
          aria-label="Close navigation"
        />
      )}

      <main className="main-area">
        <header className="topbar">
          <button
            className="icon-button mobile-menu"
            onClick={() => setOpen(true)}
            aria-label="Open menu"
          >
            <Menu />
          </button>

          <div>
            <span className="eyebrow">
              YOUR LEARNING SPACE
            </span>
            <strong>You're doing great today!</strong>
          </div>

          <div className="topbar-right">
            <span className="today-pill">
              A happy place to learn ☀️
            </span>

            <div className="avatar small">
              {(user?.name || "S")
                .slice(0, 1)
                .toUpperCase()}
            </div>
          </div>
        </header>

        <div className="page-content">
          {children}
        </div>
      </main>
    </div>
  );
}

function ProtectedShell({ children, role }) {
  return (
    <Protected role={role}>
      <Shell>{children}</Shell>
    </Protected>
  );
}

export default function App() {
  return (
    <Routes>
      <Route path="/" element={<HomePage />} />

      <Route
        path="/login"
        element={<AuthPage mode="login" />}
      />

      <Route
        path="/register"
        element={<AuthPage mode="register" />}
      />

      <Route
        path="/student"
        element={
          <ProtectedShell role="student">
            <StudentDashboard />
          </ProtectedShell>
        }
      />

      <Route
        path="/parent"
        element={
          <ProtectedShell role="parent">
            <ParentDashboard />
          </ProtectedShell>
        }
      />

      <Route
        path="/learning"
        element={
          <ProtectedShell>
            <LearningPage />
          </ProtectedShell>
        }
      />

      <Route
        path="/games"
        element={
          <ProtectedShell>
            <GamesPage />
          </ProtectedShell>
        }
      />

      <Route
        path="/progress"
        element={
          <ProtectedShell>
            <ProgressPage />
          </ProtectedShell>
        }
      />

      <Route
        path="/settings"
        element={
          <ProtectedShell>
            <SettingsPage />
          </ProtectedShell>
        }
      />

      <Route
        path="*"
        element={<Navigate to="/" replace />}
      />
    </Routes>
  );
}