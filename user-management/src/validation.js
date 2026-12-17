export const ROLES = ["Admin", "Editor", "Viewer"];

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

export function validateUser(values, users, editingId) {
  const errors = {};
  if (!values.name.trim()) errors.name = "Name is required";
  const email = values.email.trim();
  if (!email) errors.email = "Email is required";
  else if (!EMAIL_RE.test(email)) errors.email = "Enter a valid email address";
  else if (users.some((u) => u.id !== editingId && u.email.toLowerCase() === email.toLowerCase()))
    errors.email = "This email is already in use";
  if (!values.role) errors.role = "Please select a role";
  return errors;
}
