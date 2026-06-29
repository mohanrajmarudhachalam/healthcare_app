# Aevum Health — Admin Console (Standalone)

A standalone React web app for Aevum Health staff to manage all bookings.
This codebase is independent from the customer-facing app and is meant to be
deployed as its own Emergent project (or any static host).

---

## What it does

- Login with the admin password (set in the backend's `ADMIN_PASSWORD` env var)
- View **all bookings** across all customers
- Stats: total, confirmed, completed, revenue (₹)
- Filter by status (All / Confirmed / Completed / Cancelled)
- Search by customer name, phone, address, or service
- Per-booking actions: **Complete**, **Cancel**, **Reopen**

---

## Setup

```bash
cd /app/admin-frontend
yarn install
```

Create `.env` (copy from `.env.example`):

```
REACT_APP_BACKEND_URL=https://your-aevum-backend.example.com
```

> No trailing slash. The app calls `${REACT_APP_BACKEND_URL}/api/admin/*`.

---

## Run locally

The customer frontend already occupies port 3000 in this project, so stop it
first if you want to run the admin locally for testing:

```bash
sudo supervisorctl stop frontend
cd /app/admin-frontend
yarn start
# → http://localhost:3000
```

---

## Build

```bash
yarn build
# Static files in ./build
```

---

## Deploy as a separate Emergent app

1. Push this folder (`/app/admin-frontend`) to a new GitHub repository
2. Create a new Emergent project and connect it to the repo
3. Set env var in the new project:
   `REACT_APP_BACKEND_URL=https://health-assist-hub-2.emergent.host`
   (or wherever your Aevum backend lives)
4. Deploy. The admin app will get its own URL — keep that URL private and
   share it only with staff.
5. (Optional, recommended) On the **backend's** project, restrict CORS:
   set `CORS_ORIGINS` env var to:
   `https://your-customer-app.emergent.host,https://your-admin-app.emergent.host`

---

## Credentials

The admin password is the value of `ADMIN_PASSWORD` in the backend's `.env`.
Default in development: `aevum-admin-2025` — change this in production.

---

## API surface used

All routes are on the same Aevum backend, prefixed `/api`:

| Method | Path                                  | Header              |
|-------:|---------------------------------------|---------------------|
| POST   | `/api/admin/login`                    | —                   |
| GET    | `/api/admin/bookings?status=&q=`      | `X-Admin-Token`     |
| GET    | `/api/admin/stats`                    | `X-Admin-Token`     |
| PATCH  | `/api/admin/bookings/{id}/status`     | `X-Admin-Token`     |
