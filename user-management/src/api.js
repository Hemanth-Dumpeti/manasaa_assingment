// REST client for JSON Server (see db.json). Base URL is configurable via .env.
const BASE = import.meta.env.VITE_API_URL || "http://localhost:3001";

async function request(path, options = {}) {
  const res = await fetch(`${BASE}${path}`, {
    headers: { "Content-Type": "application/json" },
    ...options,
  });
  if (!res.ok) throw new Error(`Request failed (${res.status})`);
  return res.status === 204 ? null : res.json();
}

export const usersApi = {
  list: () => request("/users"),
  create: (user) => request("/users", { method: "POST", body: JSON.stringify(user) }),
  update: (id, user) => request(`/users/${id}`, { method: "PUT", body: JSON.stringify({ id, ...user }) }),
  remove: (id) => request(`/users/${id}`, { method: "DELETE" }),
};
