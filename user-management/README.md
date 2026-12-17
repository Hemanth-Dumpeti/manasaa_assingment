# User Management (Vite + React + JSON Server)

Assignment 1: CRUD app with pagination, live search/filter, validation, toasts, and loading/empty states.

## Run

```bash
npm install
npm start        # starts JSON Server (http://localhost:3001) and Vite (http://localhost:5173)
```

Or run them separately: `npm run api` and `npm run dev`.

## Structure

- `db.json`: JSON Server database (persists all CRUD changes)
- `src/api.js`: REST client (`VITE_API_URL` overrides the base URL)
- `src/validation.js`: form rules (required fields, email format, role, duplicate email)
- `src/components/`: `UserTable`, `UserForm`, `ConfirmDialog`, `Pagination`, `Toasts`
- `src/hooks/useToasts.js`: toast notifications

## Testing the error toast

Stop the API (`Ctrl+C` on the `api` process) and try creating, editing or deleting a user.
