# Prakrit for Institutions — Pilot Facility Onboarding Guide

**Pilot facility: Ananya's Nana Nani Homes, Coimbatore**
**For each new facility, run Steps 1–7 once. After that, everything runs through the app.**

---

## Step 1 — Create the Institution Record

Go to **Supabase SQL Editor** and run:

```sql
INSERT INTO institutions (slug, name, type, city, plan)
VALUES ('nana-nani-coimbatore', 'Ananya''s Nana Nani Homes', 'retirement_home', 'Coimbatore', 'pilot');
```

The `slug` becomes the base URL for all three portals:
- Staff: `yourapp.com/institution/nana-nani-coimbatore/staff`
- Admin: `yourapp.com/institution/nana-nani-coimbatore/admin`
- Family: `yourapp.com/institution/nana-nani-coimbatore/family`

> For future facilities, replace the slug, name, and city. Keep `plan` as `pilot`.
> Type options: `retirement_home`, `hospital`, `diagnostic_lab`, `other`

---

## Step 2 — Create the Admin User

1. Go to **Supabase Dashboard → Authentication → Users → Add user**
2. Enter the admin's email and a temporary password
3. Copy the **User ID** (UUID) that appears next to the new user

Then in SQL Editor:

```sql
INSERT INTO user_roles (user_id, role, managed_institution_slug)
VALUES ('<paste-user-id-here>', 'institution_admin', 'nana-nani-coimbatore');
```

The admin can now log in at `yourapp.com/institution/nana-nani-coimbatore/admin`.

---

## Step 3 — Admin Logs In

URL: `yourapp.com/institution/nana-nani-coimbatore/admin`

Use the email + password from Step 2. They land on the Admin Dashboard Overview.

> For the go-live checklist, admin can go to **Admin → Go-Live** in the sidebar.

---

## Step 4 — Add Residents

Run once per resident in SQL Editor:

```sql
INSERT INTO institution_residents (institution_id, name, dob, gender, room, ward)
SELECT id, 'Resident Name', '1945-03-12', 'male', '101', 'Phase 1'
FROM institutions WHERE slug = 'nana-nani-coimbatore';
```

**Fields:**
- `name` — full name
- `dob` — date of birth in `YYYY-MM-DD` format
- `gender` — `male`, `female`, or `other`
- `room` — room/unit number as a string (e.g. `'A-12'`)
- `ward` — use phase name (e.g. `'Phase 1'`, `'Phase 2'`) since Nana Nani Homes is organised by phases

For bulk import, batch them in one statement:

```sql
INSERT INTO institution_residents (institution_id, name, dob, gender, room, ward)
SELECT i.id, r.name, r.dob::date, r.gender, r.room, r.ward
FROM institutions i,
(VALUES
  ('Resident One',   '1945-03-12', 'male',   'A-101', 'Phase 1'),
  ('Resident Two',   '1950-07-22', 'female', 'A-102', 'Phase 1'),
  ('Resident Three', '1938-11-05', 'male',   'B-201', 'Phase 2')
) AS r(name, dob, gender, room, ward)
WHERE i.slug = 'nana-nani-coimbatore';
```

---

## Step 5 — Add Staff (Caretakers / Nurses)

Do this **for each staff member**, in order:

**5a — Create the auth account in Supabase Dashboard**
1. Go to **Supabase Dashboard → Authentication → Users → Add user**
2. Enter the staff member's email and set a password (you choose it, share it with them)
3. Click **Create user** — no need to copy the User ID

**5b — Insert the staff record in SQL Editor**

```sql
INSERT INTO institution_staff (institution_id, name, email, role, status)
SELECT id, 'Staff Name', 'staff@nanananihomes.in', 'caretaker', 'invited'
FROM institutions WHERE slug = 'nana-nani-coimbatore';
```


**Roles:** `caretaker`, `head_nurse`, `admin`, `doctor`

> **Status `invited`** is a tracking marker — it automatically flips to `active` the first time the staff member logs in. You can see who has activated vs not by checking this field in the dashboard.

**5c — Staff logs in**
1. Share the URL and credentials (email + password) with the staff member
2. They go to `yourapp.com/institution/nana-nani-coimbatore/staff/login`
3. They log in with the email + password you set — no sign-up step needed
4. The app links them to the facility automatically and their status becomes `active`

For multiple staff members, run 5a for each in the dashboard, then batch insert in SQL:

```sql
INSERT INTO institution_staff (institution_id, name, email, role, status)
SELECT i.id, s.name, s.email, s.role, 'invited'
FROM institutions i,
(VALUES
  ('Staff Name 1', 'staff1@nanananihomes.in', 'caretaker'),
  ('Staff Name 2', 'staff2@nanananihomes.in', 'head_nurse'),
  ('Dr. Name',     'doctor@nanananihomes.in', 'doctor')
) AS s(name, email, role)
WHERE i.slug = 'nana-nani-coimbatore';
```

---

## Step 6 — Add Medications per Resident

```sql
INSERT INTO institution_medications (resident_id, institution_id, name, dose, frequency, time_of_day)
SELECT r.id, r.institution_id, 'Amlodipine', '5mg', 'Once daily', ARRAY['morning']
FROM institution_residents r
JOIN institutions i ON i.id = r.institution_id
WHERE i.slug = 'nana-nani-coimbatore' AND r.name = 'Resident Name';
```

**`time_of_day` options:** `morning`, `afternoon`, `evening`, `night` (array, can combine)

For multiple meds per resident:

```sql
INSERT INTO institution_medications (resident_id, institution_id, name, dose, frequency, time_of_day)
SELECT r.id, r.institution_id, m.name, m.dose, m.frequency, m.times
FROM institution_residents r
JOIN institutions i ON i.id = r.institution_id,
(VALUES
  ('Amlodipine',   '5mg',  'Once daily', ARRAY['morning']),
  ('Metformin',    '500mg','Twice daily', ARRAY['morning', 'evening']),
  ('Atorvastatin', '10mg', 'Once daily',  ARRAY['night'])
) AS m(name, dose, frequency, times)
WHERE i.slug = 'nana-nani-coimbatore' AND r.name = 'Resident Name';
```

---

## Step 7 — Add Family Access per Resident

```sql
INSERT INTO institution_family_access (resident_id, institution_id, name, relationship, email)
SELECT r.id, r.institution_id, 'Family Member Name', 'Son', 'family@gmail.com'
FROM institution_residents r
JOIN institutions i ON i.id = r.institution_id
WHERE i.slug = 'nana-nani-coimbatore' AND r.name = 'Resident Name';
```

**How family activates their account:**
1. Family member goes to `yourapp.com/institution/nana-nani-coimbatore/family/login`
2. Signs up using the **exact same email** entered above
3. They are automatically linked to their resident — no extra steps

---

## Step 8 — Staff Starts the First Round

URL: `yourapp.com/institution/nana-nani-coimbatore/staff`

1. Staff logs in → sees resident list sorted by priority
2. Taps a resident → enters vitals (BP, sugar, weight, temp)
3. Saves → AI pattern check fires automatically in the background
4. If a threshold is breached → alert appears instantly and is visible in Admin → Alerts

---

## Step 9 — Admin Monitors

URL: `yourapp.com/institution/nana-nani-coimbatore/admin`

- **Overview** — live resident status, activity feed
- **Alerts** — critical and watch alerts, resolve/review
- **Meds** — 7-day adherence heatmap per phase/ward
- **Briefing** — doctor round notes
- **Report** — weekly KPIs, Excel/CSV export, Print

---

## Adding a Second Facility

Repeat Steps 1–7 with a new slug (e.g. `nana-nani-phase3`). Each facility is fully isolated — separate residents, staff, data, and URLs.

---

## Quick Reference — Nana Nani Homes Portal URLs

| Portal | URL | Who uses it |
|---|---|---|
| Staff mobile | `/institution/nana-nani-coimbatore/staff` | Caretakers, nurses |
| Admin dashboard | `/institution/nana-nani-coimbatore/admin` | Facility admin, head nurse |
| Family portal | `/institution/nana-nani-coimbatore/family` | Resident's family members |
| Staff login | `/institution/nana-nani-coimbatore/staff/login` | First-time staff activation |
| Family login | `/institution/nana-nani-coimbatore/family/login` | First-time family activation |

---

## Facility Reference

| Field | Value |
|---|---|
| Name | Ananya's Nana Nani Homes |
| Slug | `nana-nani-coimbatore` |
| Type | Retirement community / senior living |
| City | Coimbatore |
| Address | Kasthurinaickenpalayam, Near KS Garden, Vadavalli Post, Coimbatore – 641041 |
| Phone | +91 90437 40000 |
| Email | nanananihomes@ananyas.com |
| Website | nanananihomes.in |

---

*Prepared: August 2026 · PrakritAI / prakrit.ai*
