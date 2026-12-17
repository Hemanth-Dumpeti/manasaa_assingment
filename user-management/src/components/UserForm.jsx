import { useState } from "react";
import { ROLES, validateUser } from "../validation.js";

export default function UserForm({ user, users, busy, onSave, onClose }) {
  const [values, setValues] = useState({
    name: user?.name ?? "",
    email: user?.email ?? "",
    role: user?.role ?? "",
  });
  const [errors, setErrors] = useState({});

  const set = (key) => (e) => {
    setValues((v) => ({ ...v, [key]: e.target.value }));
    if (errors[key]) setErrors((er) => ({ ...er, [key]: undefined }));
  };

  const submit = (e) => {
    e.preventDefault();
    const found = validateUser(values, users, user?.id);
    setErrors(found);
    if (Object.keys(found).length) return;
    onSave({ name: values.name.trim(), email: values.email.trim(), role: values.role });
  };

  const err = (k) => errors[k] && <div className="err" role="alert">{errors[k]}</div>;

  return (
    <div className="overlay" onClick={onClose}>
      <form className="modal" noValidate onClick={(e) => e.stopPropagation()} onSubmit={submit}>
        <h2>{user ? "Edit user" : "Add user"}</h2>

        <div className="field">
          <label htmlFor="name">Name</label>
          <input id="name" autoFocus className={errors.name ? "invalid" : ""} value={values.name} onChange={set("name")} />
          {err("name")}
        </div>

        <div className="field">
          <label htmlFor="email">Email</label>
          <input id="email" type="email" className={errors.email ? "invalid" : ""} value={values.email} onChange={set("email")} />
          {err("email")}
        </div>

        <div className="field">
          <label htmlFor="role">Role</label>
          <select id="role" className={errors.role ? "invalid" : ""} value={values.role} onChange={set("role")}>
            <option value="">Select a role…</option>
            {ROLES.map((r) => <option key={r}>{r}</option>)}
          </select>
          {err("role")}
        </div>

        <div className="modal-actions">
          <button type="button" className="btn" onClick={onClose} disabled={busy}>Cancel</button>
          <button type="submit" className="btn primary" disabled={busy}>{busy ? "Saving…" : "Save"}</button>
        </div>
      </form>
    </div>
  );
}
