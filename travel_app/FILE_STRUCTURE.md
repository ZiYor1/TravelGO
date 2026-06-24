# 📂 TravelGo - Complete File Structure

Daftar lengkap semua file dalam project TravelGo dengan deskripsi.

---

## 📋 Root Level Files

### 1. **app.py** (600+ lines)
   - Main Flask application
   - Database models (User, Booking, Promo, Review)
   - All routes & endpoints
   - Authentication logic
   - Promo system
   - Admin functions
   - Sample data initialization
   - **Action**: Run this file to start app

### 2. **requirements.txt**
   - Python dependencies list
   - Flask==2.3.0
   - Flask-SQLAlchemy==3.0.5
   - SQLAlchemy==2.0.23
   - Werkzeug==2.3.0
   - **Action**: `pip install -r requirements.txt`

### 3. **README.md**
   - Complete project overview
   - Features list
   - Quick start guide
   - Promo codes available
   - Service pricing
   - Project structure
   - Technologies used
   - Future enhancements
   - **Read for**: Project overview

### 4. **SETUP.md**
   - Step-by-step installation guide
   - Prerequisites
   - Environment setup
   - Dependencies installation
   - Configuration steps
   - How to run application
   - Default accounts
   - Database management
   - Troubleshooting section
   - Development tips
   - Production deployment
   - **Read for**: Installation help

### 5. **FEATURES.md**
   - Comprehensive features documentation
   - User features detailed
   - Admin features detailed
   - Technical features
   - Database structure
   - Security features
   - Performance optimizations
   - UI/UX features
   - Customization guide
   - **Read for**: Detailed feature info

### 6. **TESTING.md**
   - Complete testing checklist
   - User journey testing
   - Registration & auth testing
   - Booking process testing
   - Admin testing
   - Promo testing
   - Database testing
   - UI/UX testing
   - Security testing
   - Performance testing
   - **Read for**: Testing procedure

### 7. **DOCUMENTATION.md**
   - Index of all documentation
   - Quick reference guide
   - Panduan berdasarkan kebutuhan
   - FAQ section
   - Development status
   - Learning path
   - **Read for**: Navigation & overview

### 8. **SUMMARY.md**
   - Quick status summary
   - Implementation checklist
   - Tech stack
   - Quick start
   - Pricing overview
   - Promo codes list
   - **Read for**: Quick overview (START HERE!)

---

## 📁 instance/ Folder
(Dibuat otomatis saat pertama run)

### travel_agency.db
   - SQLite database file
   - Contains: Users, Bookings, Promos, Reviews
   - Auto-created & managed by SQLAlchemy
   - **Action**: Delete to reset database

---

## 📁 static/ Folder
(Client-side assets)

### 1. **style.css** (300+ lines)
   - All custom CSS styling
   - Bootstrap customization
   - Color variables (--primary, --accent, --muted, etc)
   - Component styles (navbar, cards, forms, buttons)
   - Animations (fade in, hover effects, transitions)
   - Responsive breakpoints
   - Modern design patterns
   - **Purpose**: Styling semua elemen

### 2. **script.js** (100+ lines)
   - JavaScript functionality
   - Service pill selection
   - Promo code checker
   - Rating system
   - Form handling
   - AJAX calls
   - User interactions
   - **Purpose**: Interactive features

---

## 📁 templates/ Folder
(HTML templates - Jinja2)

### 1. **index.html** (450+ lines)
   - Homepage
   - Hero section dengan booking form
   - Service pill selector
   - Stats cards
   - Features showcase
   - Destinations display
   - FAQ section
   - Navigation bar (responsive)
   - **Access**: http://localhost:5000/

### 2. **login.html** (100+ lines)
   - Login page
   - Email & password form
   - Error messages
   - Link ke register page
   - Center card layout
   - **Access**: http://localhost:5000/login

### 3. **register.html** (100+ lines)
   - Registration form
   - Nama, Email, Phone, Password fields
   - Validation messages
   - Link ke login page
   - **Access**: http://localhost:5000/register

### 4. **dashboard.html** (150+ lines)
   - User dashboard (post-login)
   - Welcome message
   - Statistics cards (pesanan, transaksi, confirmed)
   - Recent bookings table
   - Quick action buttons
   - Responsive layout
   - **Access**: http://localhost:5000/dashboard

### 5. **profile.html** (120+ lines)
   - User profile page
   - Personal information display
   - Statistics section
   - Settings area (future)
   - Account management
   - **Access**: http://localhost:5000/profile

### 6. **daftar.html** (180+ lines)
   - Booking history/list page
   - Search & filter form
   - Pagination with navigation
   - Bookings table
   - Delete & detail buttons
   - Responsive table
   - **Access**: http://localhost:5000/daftar-pesanan

### 7. **konfirmasi.html** (110+ lines)
   - Booking confirmation page
   - Detail booking display
   - Summary card
   - Next steps instructions
   - Action buttons (pesan lagi, check history)
   - **Access**: http://localhost:5000/konfirmasi/<id>

### 8. **review.html** (120+ lines)
   - Review form page
   - Booking detail summary
   - 5-star rating selector
   - Comment textarea
   - Submit button
   - **Access**: http://localhost:5000/review/<booking_id>

### 9. **admin.html** (120+ lines)
   - Admin dashboard page
   - Statistics display (users, bookings, revenue)
   - Recent bookings table
   - Admin navigation
   - Quick links
   - **Access**: http://localhost:5000/admin (admin only)

### 10. **admin_promo.html** (120+ lines)
   - Promo management page
   - Add promo form
   - Promo list table
   - Delete promo buttons
   - Status display
   - **Access**: http://localhost:5000/admin/promo (admin only)

---

## 📊 Database Schema

### Tables (Auto-created)

#### user table
```
id (PK)          → Integer
email            → String (unique)
password         → String (hashed)
nama             → String
phone            → String
created_at       → DateTime
```

#### booking table
```
id (PK)          → Integer
user_id (FK)     → Integer (references user)
nama             → String
layanan          → String (Pesawat/Kereta/Bus/Hotel/Villa)
asal             → String
tujuan           → String
tanggal          → String (date)
penumpang        → Integer
kelas            → String (Ekonomi/Bisnis/VIP)
kontak           → String
harga            → Float
status           → String (Menunggu Pembayaran/Confirmed)
promo            → String
created_at       → DateTime
```

#### promo table
```
id (PK)          → Integer
code (UK)        → String (unique)
discount         → Float (percentage)
description      → String
is_active        → Boolean
```

#### review table
```
id (PK)          → Integer
user_id (FK)     → Integer (references user)
layanan          → String
rating           → Integer (1-5)
komentar         → Text
created_at       → DateTime
```

---

## 🔄 Routes Map

### Public Routes (No Auth Required)
- GET `/` → Homepage
- GET `/login` → Login page
- POST `/login` → Process login
- GET `/register` → Register page
- POST `/register` → Process registration
- GET `/check-promo/<code>` → Check promo validity (AJAX)

### Protected Routes (Auth Required)
- GET `/dashboard` → User dashboard
- GET `/profile` → User profile
- GET `/daftar-pesanan` → Booking history
- POST `/submit` → Submit booking form
- GET `/konfirmasi/<id>` → Booking confirmation
- GET `/review/<id>` → Review form
- POST `/review/<id>` → Submit review
- GET `/hapus/<id>` → Delete booking
- GET `/logout` → Logout

### Admin Routes (Admin Only)
- GET `/admin` → Admin dashboard
- GET `/admin/promo` → Promo management
- POST `/admin/promo` → Add promo
- GET `/admin/promo/delete/<id>` → Delete promo

---

## 🎯 Key Implementations

### Models (app.py)
- User model dengan password hashing
- Booking model dengan user foreign key
- Promo model untuk kode diskon
- Review model untuk rating & komentar

### Routes (app.py)
- Authentication routes (login, register, logout)
- Booking routes (submit, history, confirm)
- Review routes
- Admin routes
- API routes (promo check)

### Functions (app.py)
- `login_required()` decorator
- `validate_email()` function
- `calculate_price()` function
- `check_promo()` route
- Admin access control

### Templates (Jinja2)
- Session variables: `session['user_id']`, `session['user_name']`
- Loop: `{% for item in items %}`
- Conditional: `{% if condition %}`
- Formatting: `{{ value | format }}`

### Styling (style.css)
- CSS variables untuk color scheme
- Flexbox & Grid layout
- Bootstrap integration
- Custom animations & transitions
- Responsive design

### JavaScript (script.js)
- Event listeners
- Fetch API untuk AJAX
- DOM manipulation
- Form validation

---

## 📦 Installation Files

### requirements.txt contains:
```
Flask==2.3.0
Flask-SQLAlchemy==3.0.5
SQLAlchemy==2.0.23
Werkzeug==2.3.0
```

---

## 🗂️ Complete File Tree

```
c:\travel_app\
├── 📄 app.py                          (Main application)
├── 📄 requirements.txt                (Dependencies)
├── 📄 README.md                       (Overview)
├── 📄 SETUP.md                        (Setup guide)
├── 📄 FEATURES.md                     (Features documentation)
├── 📄 TESTING.md                      (Testing checklist)
├── 📄 DOCUMENTATION.md                (Documentation index)
├── 📄 SUMMARY.md                      (Quick summary)
├── 📄 FILE_STRUCTURE.md               (This file)
├── 📁 instance/
│   └── travel_agency.db              (Database - auto-created)
├── 📁 static/
│   ├── style.css                     (CSS styling)
│   └── script.js                     (JavaScript)
└── 📁 templates/
    ├── index.html                    (Homepage)
    ├── login.html                    (Login)
    ├── register.html                 (Register)
    ├── dashboard.html                (User dashboard)
    ├── profile.html                  (Profile)
    ├── daftar.html                   (Booking history)
    ├── konfirmasi.html               (Confirmation)
    ├── review.html                   (Review form)
    ├── admin.html                    (Admin dashboard)
    └── admin_promo.html              (Promo management)
```

---

## 💡 Usage Tips

### For Development
1. Modify code di app.py, templates, static files
2. Flask auto-reload saat file berubah (debug mode ON)
3. Database auto-migrate jika ada schema changes
4. Check browser console untuk JS errors
5. Check terminal untuk Python errors

### For Data
1. Database file: `instance/travel_agency.db`
2. Delete untuk reset semua data
3. Admin user auto-created: admin@travelgo.com / admin123
4. Sample promos auto-loaded saat startup

### For Styling
1. Main CSS variables di atas style.css
2. Bootstrap classes di templates
3. Custom CSS di style.css
4. Responsive design dengan Bootstrap grid

### For Features
1. New routes di app.py
2. New templates di templates/ folder
3. New styling di style.css
4. New JS functions di script.js

---

## ✅ File Checklist

- [x] app.py - Main application
- [x] requirements.txt - Dependencies
- [x] style.css - Styling
- [x] script.js - JavaScript
- [x] index.html - Homepage
- [x] login.html - Auth
- [x] register.html - Auth
- [x] dashboard.html - User dashboard
- [x] profile.html - User profile
- [x] daftar.html - Booking history
- [x] konfirmasi.html - Confirmation
- [x] review.html - Review
- [x] admin.html - Admin dashboard
- [x] admin_promo.html - Promo management
- [x] README.md - Documentation
- [x] SETUP.md - Setup guide
- [x] FEATURES.md - Features doc
- [x] TESTING.md - Testing guide
- [x] DOCUMENTATION.md - Doc index
- [x] SUMMARY.md - Summary
- [x] FILE_STRUCTURE.md - This file

---

## 🚀 Next Steps

1. Read DOCUMENTATION.md untuk navigasi
2. Read SUMMARY.md untuk overview
3. Follow SETUP.md untuk installation
4. Follow TESTING.md untuk testing
5. Read FEATURES.md untuk detail fitur
6. Explore templates untuk UI/UX
7. Modify app.py untuk customization

---

**Last Updated:** 2026
**Version:** 1.0
**Total Files:** 22
**Total Lines of Code:** 2000+
**Status:** Production Ready ✅
