# Setup Guide - TravelGo

Panduan lengkap untuk setup dan menjalankan TravelGo di komputer Anda.

## Prerequisites

- Python 3.7+
- pip (Python package manager)
- Browser modern (Chrome, Firefox, Safari, Edge)

## Langkah-Langkah Setup

### 1. Persiapan Environment

```bash
# Buka command prompt atau terminal
# Masuk ke direktori project
cd c:\travel_app

# (Optional) Buat virtual environment
python -m venv venv

# Aktivasi virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

Paket yang akan diinstall:
- Flask (web framework)
- Flask-SQLAlchemy (database ORM)
- SQLAlchemy (database toolkit)
- Werkzeug (utilities)

### 3. Konfigurasi Aplikasi

Buka file `app.py` dan ubah konfigurasi jika diperlukan:

```python
app.config['SECRET_KEY'] = 'your-secret-key-change-this'  # Ganti dengan secret key yang aman
```

### 4. Jalankan Aplikasi

```bash
python app.py
```

Output yang akan muncul:
```
 * Running on http://127.0.0.1:5000
 * Debugger is active!
```

### 5. Akses Aplikasi

Buka browser dan akses:
- **Homepage**: http://localhost:5000/
- **Admin Panel**: http://localhost:5000/admin

## Akun Default

Saat startup, aplikasi akan membuat admin user otomatis:

**Admin Account:**
- Email: `admin@travelgo.com`
- Password: `admin123`

**Test User Account:**
Buat sendiri dengan klik tombol "Daftar" di homepage.

## Database

- **Database Type**: SQLite
- **File Location**: `instance/travel_agency.db`
- **Reset Database**: Hapus file `travel_agency.db` dan restart aplikasi

Tabel database yang akan dibuat:
- `user` - Data pengguna
- `booking` - Riwayat pesanan
- `promo` - Kode promo
- `review` - Review dan rating

## Troubleshooting

### Error: Port 5000 sudah digunakan

```bash
# Ubah port di app.py
app.run(debug=True, port=5001)  # Ganti ke port lain
```

### Error: Module not found

```bash
# Pastikan sudah install dependencies
pip install -r requirements.txt

# Cek virtual environment aktif (ada prefix di terminal)
```

### Database error

```bash
# Hapus database dan jalankan ulang
rm instance/travel_agency.db
python app.py
```

### Template not found error

Pastikan struktur folder benar:
```
travel_app/
├── app.py
├── templates/        # Folder templates harus ada
├── static/           # Folder static harus ada
└── instance/         # Folder instance akan dibuat otomatis
```

## Development Mode

Aplikasi sudah berjalan dalam mode development dengan:
- Auto-reload saat ada perubahan code
- Error debugger aktif
- Detailed error messages

## Deployment (Production)

Untuk production environment, gunakan WSGI server seperti Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:8000 app:app
```

## Tips & Tricks

### 1. Bypass Login untuk Testing

Untuk skip login process, ubah rute di `app.py`:
```python
# Temporary untuk testing
@app.route('/')
def home():
    session['user_id'] = 1  # Set default user
    return render_template('index.html')
```

### 2. Lihat SQL Queries

```python
# Di app.py
app.config['SQLALCHEMY_ECHO'] = True  # Print semua SQL queries
```

### 3. Reset Admin Password

```python
# Jalankan di Python shell
from app import app, db, User
from werkzeug.security import generate_password_hash

with app.app_context():
    admin = User.query.filter_by(email='admin@travelgo.com').first()
    admin.password = generate_password_hash('newpassword')
    db.session.commit()
```

## Next Steps

1. ✅ Setup selesai
2. 📝 Buat test account di `/register`
3. 🎫 Coba buat booking
4. 👤 Lihat dashboard dan profil
5. 🏆 Test promo codes
6. 👨‍💼 Login sebagai admin untuk manage promo

## Support Files

- `README.md` - Overview dan fitur
- `SETUP.md` - Panduan ini (setup)
- `requirements.txt` - Python dependencies

---

Last Updated: 2026
