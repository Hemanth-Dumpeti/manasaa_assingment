import { useEffect, useMemo, useState } from "react";
import { usersApi } from "./api.js";
import { ROLES } from "./validation.js";
import { useToasts } from "./hooks/useToasts.js";
import UserTable from "./components/UserTable.jsx";
import UserForm from "./components/UserForm.jsx";
import ConfirmDialog from "./components/ConfirmDialog.jsx";
import Pagination from "./components/Pagination.jsx";
import Toasts from "./components/Toasts.jsx";

export default function App() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true); 
  const [busy, setBusy] = useState(false);
  const [search, setSearch] = useState("");
  const [roleFilter, setRoleFilter] = useState("");
  const [page, setPage] = useState(1);
  const [pageSize, setPageSize] = useState(5);
  const [formUser, setFormUser] = useState(undefined); // undefined = closed, null = new, object = edit
  const [deleteUser, setDeleteUser] = useState(null);
  const { toasts, notify } = useToasts();

  useEffect(() => {
    usersApi
      .list()
      .then(setUsers)
      .catch(() => notify("error", "Failed to load users. Is the API running?"))
      .finally(() => setLoading(false));
  }, [notify]);

  useEffect(() => setPage(1), [search, roleFilter, pageSize]);

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    return users.filter(
      (u) =>
        (!roleFilter || u.role === roleFilter) &&
        (!q || [u.name, u.email, u.role].some((v) => v.toLowerCase().includes(q)))
    );
  }, [users, search, roleFilter]);

  const pages = Math.max(1, Math.ceil(filtered.length / pageSize));
  const current = Math.min(page, pages);
  const rows = filtered.slice((current - 1) * pageSize, current * pageSize);

  async function handleSave(values) {
    const editing = formUser?.id;
    setBusy(true);
    try {
      if (editing) {
        const updated = await usersApi.update(editing, values);
        setUsers((list) => list.map((u) => (u.id === updated.id ? updated : u)));
        notify("success", "User updated");
      } else {
        const created = await usersApi.create(values);
        setUsers((list) => [...list, created]);
        notify("success", "User created");
      }
      setFormUser(undefined);
    } catch {
      notify("error", editing ? "Failed to update user" : "Failed to create user");
    } finally {
      setBusy(false);
    }
  }

  async function handleDelete() {
    setBusy(true);
    try {
      await usersApi.remove(deleteUser.id);
      setUsers((list) => list.filter((u) => u.id !== deleteUser.id));
      notify("success", "User deleted");
      setDeleteUser(null);
    } catch {
      notify("error", "Failed to delete user");
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="wrap">
      <h1>User Management</h1>
      <p className="sub">Create, update, search and delete users.</p>

      <div className="toolbar">
        <input
          className="grow"
          type="search"
          placeholder="Search by name, email or role…"
          aria-label="Search users"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <select aria-label="Filter by role" value={roleFilter} onChange={(e) => setRoleFilter(e.target.value)}>
          <option value="">All roles</option>
          {ROLES.map((r) => <option key={r}>{r}</option>)}
        </select>
        <button className="btn primary" onClick={() => setFormUser(null)}>+ Add user</button>
      </div>

      <div className="card">
        <UserTable
          rows={rows}
          loading={loading}
          hasUsers={users.length > 0}
          onEdit={setFormUser}
          onDelete={setDeleteUser}
        />
      </div>

      <Pagination total={filtered.length} page={current} pageSize={pageSize} onPage={setPage} onPageSize={setPageSize} />

      {formUser !== undefined && (
        <UserForm
          user={formUser}
          users={users}
          busy={busy}
          onSave={handleSave}
          onClose={() => !busy && setFormUser(undefined)}
        />
      )}
      {deleteUser && (
        <ConfirmDialog user={deleteUser} busy={busy} onConfirm={handleDelete} onCancel={() => !busy && setDeleteUser(null)} />
      )}
      <Toasts toasts={toasts} />
    </div>
  );
}
