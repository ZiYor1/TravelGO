# TravelGo - Complete Features Documentation

Dokumentasi lengkap semua fitur dan cara menggunakannya.

## 📚 Daftar Isi

1. [User Features](#user-features)
2. [Admin Features](#admin-features)
3. [Technical Features](#technical-features)
4. [Database Features](#database-features)
5. [Security Features](#security-features)

---

## User Features

### 1. Authentication System

#### Register (Pendaftaran)
**Path**: `/register`

Fitur:
- Form dengan field: Nama, Email, Phone, Password
- Email validation (format valid)
- Password minimum 6 karakter
- Unique email checking
- Password hashing dengan Werkzeug

Cara Pakai:
1. Klik tombol "Daftar" di navbar
2. Isi semua field form
3. Klik tombol Daftar
4. Akan redirect ke halaman login

#### Login
**Path**: `/login`

Fitur:
- Email dan password verification
- Session management
- Remember me functionality (future)
- Error handling untuk invalid credentials

Cara Pakai:
1. Klik tombol "Login" di navbar
2. Masukkan email dan password
3. Klik tombol Login
4. Jika berhasil → redirect ke dashboard

#### Logout
**Path**: `/logout`

Fitur:
- Session clearing
- Redirect ke homepage
- Flash message

Cara Pakai:
1. Klik dropdown menu di navbar
2. Pilih "Logout"
3. Confirm dan session terhapus

---

### 2. Booking System

#### Form Booking
**Path**: `/` (homepage)

Input Fields:
- **Nama Lengkap**: Text input (required)
- **Asal**: Dropdown dengan datalist kota
- **Tujuan**: Dropdown dengan datalist kota
- **Tanggal**: Date picker (required)
- **Penumpang**: Select 1-4 orang
- **Kelas**: Ekonomi/Bisnis/VIP
- **Kontak**: Email atau phone (required)
- **Layanan**: Pesawat/Kereta/Bus/Hotel/Villa
- **Kode Promo**: Optional, dengan button cek

Service Buttons:
- Klik untuk select layanan (Pesawat, Kereta, Bus, Hotel, Villa)
- Auto update dropdown value

Submit:
- Form validation sebelum submit
- Create booking di database
- Calculate harga berdasarkan layanan + kelas + penumpang
- Apply diskon jika ada promo

#### Halaman Konfirmasi
**Path**: `/konfirmasi/<id>`

Menampilkan:
- Detail pesanan lengkap
- ID Booking (untuk referensi)
- Harga total
- Status pembayaran (Menunggu Pembayaran / Confirmed)
- Langkah-langkah selanjutnya
- Option untuk pesan lagi atau cek riwayat

#### Riwayat Pesanan (Booking History)
**Path**: `/daftar-pesanan`

Fitur:
- Table dengan kolom: ID, Nama, Layanan, Rute, Tanggal, Harga, Status, Aksi
- **Pagination**: 10 pesanan per halaman dengan navigasi
- **Filter**: Berdasarkan layanan (Semua, Pesawat, Kereta, Bus, Hotel, Villa)
- **Search**: Pencarian berdasarkan asal/tujuan
- **Delete**: Hapus pesanan dengan konfirmasi
- **Detail**: Link ke halaman konfirmasi

Sorting:
- Default: Terbaru dulu (descending by ID)
- Dapat di-extend untuk sorting lain

---

### 3. Promo System

#### Promo Codes
Available Codes:
- `TRAVEL2024` - 15% diskon semua layanan
- `PESAWAT20` - 20% diskon khusus pesawat
- `LIBURAN` - 25% diskon paket liburan
- `STUDENT15` - 15% diskon untuk pelajar
- `EARLYBIRD10` - 10% diskon pemesanan awal

#### Promo Checker
**Path**: `/check-promo/<code>` (AJAX)

Fitur:
- Real-time validation
- Return: `{valid: bool, discount: float}`
- Display diskon info atau error
- Promo auto applied saat booking

Cara Pakai:
1. Isi kode promo di form booking
2. Klik tombol "Cek"
3. Jika valid → tampil persentase diskon
4. Submit booking → diskon automatic

---

### 4. Review & Rating System

#### Buat Review
**Path**: `/review/<booking_id>`

Fitur:
- Rating stars (1-5)
- Textarea untuk komentar
- Form validation
- Store ke database dengan user_id

Cara Pakai:
1. Dari dashboard atau daftar pesanan
2. Klik tombol "Review" pada pesanan
3. Pilih rating dengan klik bintang
4. (Optional) Tulis komentar
5. Klik tombol "Kirim Review"
6. Review tersimpan

#### Average Rating Display
- Homepage menampilkan average rating per layanan
- Format: ⭐ Rating: X.X/5
- Realtime update dari database

---

### 5. User Dashboard

**Path**: `/dashboard`

Fitur:
- Welcome message dengan nama user
- **Statistik Cards**:
  - Total pesanan
  - Total transaksi (sum dari harga)
  - Pesanan dikonfirmasi
- **Recent Bookings**: Table pesanan terbaru (5 rows)
- **Quick Actions**: Buttons untuk pesan baru, profile, semua pesanan

---

### 6. User Profile

**Path**: `/profile`

Menampilkan:
- Informasi pribadi (nama, email, phone, join date)
- Statistik (total pesanan, total transaksi, member status)
- Settings buttons (future features)
- Link ke profile edit (future)

---

## Admin Features

### 1. Admin Dashboard

**Path**: `/admin`

Persyaratan:
- Email harus `admin@travelgo.com`
- Otomatis dibuat saat startup

Fitur:
- **Statistik**:
  - Total Users
  - Total Bookings
  - Total Revenue (sum semua harga booking)
- **Recent Bookings**: Table 10 pesanan terbaru
- **Links**: Ke admin promo management

---

### 2. Promo Management

**Path**: `/admin/promo`

Fitur:

#### Add Promo
- Form dengan input: Kode, Diskon (%), Deskripsi
- Validation: Kode harus unique
- Success message setelah ditambah

#### List Promo
- Table dengan kolom: Kode, Diskon, Status, Aksi
- Display semua promo aktif
- Status badge (Aktif/Nonaktif)
- Delete button dengan konfirmasi

#### Delete Promo
- **Path**: `/admin/promo/delete/<id>`
- Confirm dialog
- Remove dari database
- Info message

---

## Technical Features

### 1. Session Management
- User session di Flask
- Session keys: user_id, user_name, user_email
- Auto clear saat logout
- Session timeout (configurable)

### 2. Database ORM (SQLAlchemy)
- Relationships: User → Bookings
- Cascade delete: Hapus user → hapus bookings
- Lazy loading untuk performa
- Query caching (future)

### 3. Form Validation
**Frontend** (HTML5):
- Input validation
- Required fields
- Email format

**Backend** (Python):
- Email regex validation
- Password length check
- Unique field checking
- Type conversion (int untuk penumpang)

### 4. Error Handling
- 404 untuk routes tidak ada
- 401 untuk unauthorized access
- Flash messages untuk user
- Database error handling
- Try-catch blocks

### 5. Security Features
- Password hashing (Werkzeug)
- Email validation
- SQL injection prevention (SQLAlchemy)
- Session security
- CSRF protection (Flask-WT future)
- Input sanitization

---

## Database Features

### Tables Structure

#### User Table
```sql
id: Integer (PK)
email: String(120, unique)
password: String(255, hashed)
nama: String(100)
phone: String(20)
created_at: DateTime (default: now)
bookings: Relationship
```

#### Booking Table
```sql
id: Integer (PK)
user_id: Integer (FK → User)
nama: String(100)
layanan: String(50)
asal: String(100)
tujuan: String(100)
tanggal: String(20)
penumpang: Integer
kelas: String(50)
kontak: String(100)
harga: Float
status: String(50)
promo: String(50)
created_at: DateTime
```

#### Promo Table
```sql
id: Integer (PK)
code: String(50, unique)
discount: Float
description: String(255)
is_active: Boolean (default: True)
```

#### Review Table
```sql
id: Integer (PK)
user_id: Integer (FK → User)
layanan: String(50)
rating: Integer (1-5)
komentar: Text
created_at: DateTime
```

### Database Operations
- **Create**: Insert new records
- **Read**: Query dengan filter
- **Update**: Modify existing records
- **Delete**: Remove records dengan cascade

---

## Security Features

### 1. Authentication
- Email verification
- Password hashing
- Session-based auth
- Login required decorator

### 2. Authorization
- User hanya bisa akses own bookings
- Admin hanya user tertentu
- Route protection

### 3. Input Validation
- Email regex
- Type checking
- Length validation
- Unique constraint checking

### 4. Data Protection
- No sensitive data in logs
- Database transactions
- Error message sanitization

---

## Performance Features

### 1. Database Optimization
- Indexed queries
- Lazy loading
- Connection pooling
- Query result caching (future)

### 2. Pagination
- Default 10 items per page
- Configurable page size
- Efficient SQL queries

### 3. Frontend Optimization
- CSS/JS minification (future)
- Image optimization (future)
- Lazy loading images (future)

---

## UI/UX Features

### 1. Responsive Design
- Mobile-first approach
- Bootstrap breakpoints
- Flexible grid system
- Mobile menu collapse

### 2. Animations
- Fade in/out effects
- Hover effects
- Smooth transitions
- Loading states

### 3. Visual Feedback
- Success/error messages
- Loading indicators
- Button feedback
- Form validation messages

### 4. Accessibility
- Semantic HTML
- ARIA labels (future)
- Keyboard navigation
- Color contrast

---

## Konfigurasi & Customization

### Pricing
Edit di `app.py` function `calculate_price()`:
```python
harga_dasar = {
    'Pesawat': {'Ekonomi': 800000, 'Bisnis': 1500000, 'VIP': 2500000},
    # ... customize di sini
}
```

### Kota/Destinasi
Edit di `index.html` datalist:
```html
<datalist id="kotaAsalList">
    <option value="Jakarta"></option>
    <!-- ... add more cities -->
</datalist>
```

### Promo Codes
Tambah di admin panel `/admin/promo` atau edit di seed data `app.py`

### Secret Key
Ubah di `app.py`:
```python
app.config['SECRET_KEY'] = 'your-secure-key-here'
```

---

## Future Enhancements

- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] SMS notifications
- [ ] PDF ticket generation
- [ ] Multi-language support
- [ ] Advanced analytics
- [ ] Loyalty points system
- [ ] Social login
- [ ] Mobile app
- [ ] Real-time booking availability

---

## Support & Troubleshooting

Lihat file:
- `README.md` - Overview
- `SETUP.md` - Installation & setup
- `TESTING.md` - Testing checklist

---

Last Updated: 2026
Version: 1.0
