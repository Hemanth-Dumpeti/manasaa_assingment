export default function UserTable({ rows, loading, hasUsers, onEdit, onDelete }) {
  if (loading)
    return (
      <div className="state">
        <div className="spinner" />
        Loading users…
      </div>
    );

  if (rows.length === 0)
    return (
      <div className="state">
        {hasUsers ? "No users match your search." : "No users yet. Add your first user."}
      </div>
    );

  return (
    <div className="scroll">
      <table>
        <thead>
          <tr><th>Name</th><th>Email</th><th>Role</th><th>Actions</th></tr>
        </thead>
        <tbody>
          {rows.map((u) => (
            <tr key={u.id}>
              <td>{u.name}</td>
              <td>{u.email}</td>
              <td><span className="badge">{u.role}</span></td>
              <td>
                <div className="actions">
                  <button className="btn sm" onClick={() => onEdit(u)}>Edit</button>
                  <button className="btn sm danger-text" onClick={() => onDelete(u)}>Delete</button>
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
