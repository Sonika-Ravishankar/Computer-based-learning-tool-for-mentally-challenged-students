const API_BASE =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:5000";

export const DEMO_MODE =
  import.meta.env.VITE_DEMO_MODE !== "false";

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {})
    },
    credentials: "include",
    ...options
  });

  const data = await response.json().catch(() => ({}));

  if (!response.ok) {
    throw new Error(
      data.message ||
      data.error ||
      `Request failed (${response.status})`
    );
  }

  return data;
}

export const api = {
  login: (email, password, role) =>
    request("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password, role })
    }),

  register: (name, email, password, role) =>
    request("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({
        name,
        email,
        password,
        role
      })
    }),

  getProgress: (studentId) =>
    request(`/api/progress/${studentId}`),

  saveProgress: (payload) =>
    request("/api/progress", {
      method: "POST",
      body: JSON.stringify(payload)
    })
};

export function getDemoUser(role = "student", name = "Alex") {
  return {
    id: "demo-user-1",
    name,
    email: "demo@example.com",
    role
  };
}