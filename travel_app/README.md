# TravelGo - Platform Booking Travel Profesional

Aplikasi web booking travel lengkap dengan fitur modern untuk pemesanan tiket pesawat, kereta, bus, hotel, dan villa.

## ✨ Fitur Utama

### Untuk Pengguna
- **Autentikasi Pengguna**: Register, login, dan logout dengan aman
- **Dashboard Personal**: Lihat ringkasan pesanan dan statistik
- **Booking Multi-Layanan**: Pesawat, kereta, bus, hotel, villa
- **Promo Codes**: Dapatkan diskon hingga 25% dengan kode promo
- **Riwayat Pesanan**: Kelola semua booking dengan pagination
- **Review & Rating**: Beri rating dan komentar untuk setiap layanan
- **Profil User**: Kelola data pribadi dan statistik transaksi

### Untuk Admin
- **Admin Dashboard**: Lihat statistik pengguna, pesanan, dan revenue
- **Kelola Promo**: Tambah, edit, hapus kode promo
- **Monitoring Pesanan**: Lihat detail semua pesanan dari pengguna

### Fitur Teknis
- **Sistem Pricing**: Harga berbeda per layanan dan kelas
- **Promo System**: Otomatis kalkulasi diskon dari kode promo
- **Pagination**: Tabel pesanan dengan navigasi halaman
- **Responsive Design**: Optimal di desktop, tablet, dan mobile
- **Modern UI**: Bootstrap 5 dengan custom styling
- **Database**: SQLite dengan SQLAlchemy ORM

## 🚀 Quick Start

### Instalasi

1. **Clone atau download project**
```bash
cd c:\travel_app
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Jalankan aplikasi**
```bash
python app.py
```

4. **Buka browser dan akses**
```
http://localhost:5000
```

## 📱 Cara Menggunakan

### Sebagai Pengguna Baru
1. Klik tombol **Daftar** di navbar
2. Isi form dengan email, nama, nomor telepon, dan password
3. Login dengan kredensial Anda
4. Isi form booking di halaman utama
5. Gunakan kode promo (opsional): TRAVEL2024, PESAWAT20, LIBURAN, dll
6. Lihat pesanan di Dashboard atau Riwayat Pesanan
7. Beri review untuk setiap booking

### Sebagai Admin
1. Login dengan email: **admin@travelgo.com** (harus dibuat manual terlebih dahulu)
2. Akses Admin Dashboard di `/admin`
3. Lihat statistik pengguna dan pesanan
4. Kelola promo codes di `/admin/promo`

## 🎫 Kode Promo Tersedia

| Kode | Diskon | Keterangan |
|------|--------|-----------|
| TRAVEL2024 | 15% | Semua layanan |
| PESAWAT20 | 20% | Khusus tiket pesawat |
| LIBURAN | 25% | Paket liburan |
| STUDENT15 | 15% | Untuk pelajar |
| EARLYBIRD10 | 10% | Pemesanan awal |

## 💰 Harga Layanan

### Pesawat
- Ekonomi: Rp 800.000/orang
- Bisnis: Rp 1.500.000/orang
- VIP: Rp 2.500.000/orang

### Kereta
- Ekonomi: Rp 200.000/orang
- Bisnis: Rp 400.000/orang
- VIP: Rp 600.000/orang

### Bus
- Ekonomi: Rp 150.000/orang
- Bisnis: Rp 250.000/orang
- VIP: Rp 350.000/orang

### Hotel
- Ekonomi: Rp 400.000/malam
- Bisnis: Rp 800.000/malam
- VIP: Rp 1.500.000/malam

### Villa
- Ekonomi: Rp 600.000/malam
- Bisnis: Rp 1.200.000/malam
- VIP: Rp 2.000.000/malam

## 📂 Struktur File

```
travel_app/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── instance/
│   └── travel_agency.db  # SQLite database
├── static/
│   ├── style.css         # Custom styles
│   └── script.js         # JavaScript functionality
└── templates/
    ├── index.html        # Homepage
    ├── login.html        # Login page
    ├── register.html     # Registration page
    ├── dashboard.html    # User dashboard
    ├── profile.html      # User profile
    ├── daftar.html       # Booking history
    ├── konfirmasi.html   # Booking confirmation
    ├── review.html       # Review form
    ├── admin.html        # Admin dashboard
    └── admin_promo.html  # Admin promo management
```

## 🔐 Keamanan

- Password di-hash menggunakan Werkzeug security
- Email validation sebelum registrasi
- Proteksi rute dengan login_required decorator
- CSRF protection via Flask session
- Input validation di form

## 🛠️ Teknologi

- **Backend**: Python Flask
- **Database**: SQLite3 dengan SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript
- **UI Framework**: Bootstrap 5.3.0
- **Security**: Werkzeug

## 📋 TODO / Fitur Masa Depan

- [ ] Integrasi Payment Gateway (Midtrans, Stripe)
- [ ] Email notification system
- [ ] PDF export untuk tiket
- [ ] SMS notification
- [ ] Mobile app
- [ ] Real API integration dengan penyedia transportasi
- [ ] Multi-language support (EN, ID)
- [ ] Advanced analytics untuk admin
- [ ] Loyalty points system
- [ ] Social login (Google, Facebook)

## 👨‍💻 Developer

TravelGo v1.0 - 2026

## 📞 Support

Untuk bantuan atau pertanyaan, hubungi tim support kami di support@travelgo.com

## 📄 Lisensi

Proprietary - All rights reserved © 2026 TravelGo
