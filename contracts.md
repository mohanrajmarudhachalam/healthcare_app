# API Contracts – Aevum Health

## Stack
FastAPI + MongoDB (motor). All routes prefixed `/api`.

## Env
- `ADMIN_PASSWORD` (backend/.env) — default `aevum-admin-2025`
- `MONGO_URL`, `DB_NAME` — already set

## Collections
- `services` — seeded once from mock data
- `bookings` — persistent bookings
- `admin_sessions` — simple token store

## Data shapes
Service: `{ id, title, subtitle, price, duration, rating, image, description }`
Booking: `{ id, service_id, service_title, service_image, price, duration, date, slot, name, phone, address, status, created_at }`
status ∈ `confirmed | completed | cancelled`

## Public endpoints
- `GET /api/services` → list of services (auto-seeds if empty)
- `POST /api/bookings` → create booking. Body: `{service_id, date, slot, name, phone, address}` → returns booking
- `GET /api/bookings?phone=XXXX` → list bookings for a phone number (newest first)
- `PATCH /api/bookings/{id}/cancel?phone=XXXX` → user cancels own booking (phone must match)

## Admin endpoints
- `POST /api/admin/login` → Body `{password}` → returns `{token}`
- `GET /api/admin/bookings?status=&q=` (header `X-Admin-Token`) → all bookings, optional filter
- `PATCH /api/admin/bookings/{id}/status` (header `X-Admin-Token`) Body `{status}` → updates

## Frontend changes
- `mock.js` SERVICES → fetched from `/api/services` (keep mock as fallback only)
- `lib/storage.js` → replaced with `lib/api.js` (axios calls)
- `BookingSheet.confirm` → POST `/api/bookings` then refresh
- `BookingsPage` → GET `/api/bookings?phone=<localStored phone>`; phone captured during booking and stored in localStorage as identity
- New page `/admin` (login + dashboard)

## Frontend identity
- After first booking, phone number is saved to `localStorage` (`aevum.phone`)
- Bookings tab uses this phone to fetch bookings
- "Sign in" still works but is decorative (we keep guest-by-phone semantics like the original)
