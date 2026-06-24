# TravelGo - Testing Checklist

## User Journey Testing

### ✅ Home Page
- [ ] Homepage loading sempurna tanpa error
- [ ] Navbar menampilkan Login dan Daftar buttons
- [ ] Service pills berfungsi (Pesawat, Kereta, Bus, Hotel, Villa)
- [ ] Form booking terisi dengan benar
- [ ] Promo code checker berfungsi
- [ ] Rating ditampilkan per layanan
- [ ] Mobile responsive

### ✅ Registration & Authentication
- [ ] Link Register di navbar berfungsi
- [ ] Form register dengan validasi email
- [ ] Password minimal 6 karakter
- [ ] Email unique validation
- [ ] Success message setelah register
- [ ] Redirect ke login page
- [ ] Login dengan credentials yang benar
- [ ] Login dengan email/password salah → error message
- [ ] Session tercipta setelah login
- [ ] Navbar berubah menampilkan user name dan logout button

### ✅ Dashboard User
- [ ] Akses `/dashboard` setelah login
- [ ] Tampil statistik: Total Pesanan, Total Transaksi, Pesanan Dikonfirmasi
- [ ] List pesanan terbaru dengan pagination
- [ ] Quick actions buttons bekerja
- [ ] Link ke profile, daftar pesanan, pesan baru

### ✅ Booking Process
- [ ] Isi form booking dengan semua field
- [ ] Form validation (semua field required)
- [ ] Promo code otomatis calculate diskon
- [ ] Submit form → redirect ke halaman konfirmasi
- [ ] Detail pesanan ditampilkan di konfirmasi page
- [ ] Harga dikalkulasi dengan benar
- [ ] Status awalnya "Menunggu Pembayaran"

### ✅ Booking History (Daftar Pesanan)
- [ ] Akses dari navbar "Riwayat"
- [ ] Tabel menampilkan pesanan user
- [ ] Filter by layanan bekerja
- [ ] Search by nama/asal/tujuan bekerja
- [ ] Pagination bekerja (10 per halaman)
- [ ] Delete pesanan dengan konfirmasi
- [ ] Detail button → halaman konfirmasi

### ✅ Review System
- [ ] Dari tabel pesanan, click "Review" button
- [ ] Form review dengan rating stars (1-5)
- [ ] Textarea untuk komentar opsional
- [ ] Submit review → success message
- [ ] Review disimpan ke database

### ✅ Profile Page
- [ ] Akses dari dropdown menu atau dashboard
- [ ] Tampil data pribadi: Nama, Email, Phone, Join Date
- [ ] Tampil statistik: Total pesanan, total transaksi, member status
- [ ] Settings buttons (future features)

### ✅ Logout
- [ ] Click logout button
- [ ] Session cleared
- [ ] Redirect ke home page
- [ ] Navbar kembali ke Login/Daftar buttons

## Admin Testing

### ✅ Admin Access
- [ ] Login sebagai admin@travelgo.com / admin123
- [ ] Akses `/admin` → admin dashboard
- [ ] Non-admin user tidak bisa akses admin page

### ✅ Admin Dashboard
- [ ] Tampil statistik: Total Users, Total Bookings, Total Revenue
- [ ] Table pesanan terbaru dengan 10 rows
- [ ] Column: ID, Nama, Layanan, Rute, Harga, Status, Tanggal

### ✅ Admin Promo Management
- [ ] Akses dari admin dashboard ke `/admin/promo`
- [ ] Form untuk tambah promo baru
- [ ] Input: Kode, Diskon (%), Deskripsi
- [ ] Submit → promo ditambahkan ke table
- [ ] Delete promo dengan konfirmasi
- [ ] Promo aktif langsung bisa digunakan user

## Promo Codes Testing

### ✅ Promo Functionality
- [ ] TRAVEL2024 → 15% diskon
- [ ] PESAWAT20 → 20% diskon
- [ ] LIBURAN → 25% diskon
- [ ] STUDENT15 → 15% diskon
- [ ] EARLYBIRD10 → 10% diskon
- [ ] Invalid code → error message
- [ ] Diskon auto calculate di booking form

## Database Testing

### ✅ Data Persistence
- [ ] User data tersimpan di database
- [ ] Booking data tersimpan dengan benar
- [ ] Review data tersimpan
- [ ] Promo data tersimpan
- [ ] Close aplikasi dan restart → data masih ada

## UI/UX Testing

### ✅ Responsive Design
- [ ] Desktop (1920x1080) → semua layout baik
- [ ] Tablet (768x1024) → responsive baik
- [ ] Mobile (375x667) → navbar collapse, readable
- [ ] Navbar mobile menu berfungsi

### ✅ Visual Elements
- [ ] Colors konsisten (primary, accent, muted)
- [ ] Typography readable
- [ ] Buttons hover effect terlihat
- [ ] Cards shadow dan border proper
- [ ] Forms input focus state terlihat
- [ ] Animations smooth (fade in, hover, etc)

### ✅ Accessibility
- [ ] Form labels proper associated
- [ ] Placeholder text readable
- [ ] Button text descriptive
- [ ] Links understandable
- [ ] Tab navigation works

## Performance Testing

### ✅ Loading Time
- [ ] Homepage load < 2 seconds
- [ ] Dashboard load < 1 second
- [ ] Booking submit < 1 second
- [ ] Admin dashboard load < 2 seconds

### ✅ Error Handling
- [ ] 404 untuk invalid routes
- [ ] 401 untuk unauthorized access
- [ ] Form validation errors displayed
- [ ] Database errors handled gracefully

## Security Testing

### ✅ Authentication
- [ ] Password hashed di database (tidak plain text)
- [ ] Session cookie secure
- [ ] Login required routes protected
- [ ] Admin routes protected

### ✅ Data Protection
- [ ] User hanya bisa akses own bookings
- [ ] Email validation on register
- [ ] Input validation on forms
- [ ] No SQL injection possible

## Integration Testing

### ✅ Database Integration
- [ ] SQLAlchemy ORM working correctly
- [ ] Relationships proper (User → Bookings)
- [ ] Queries optimized

### ✅ Template Integration
- [ ] All templates rendering correctly
- [ ] Static files loading (CSS, JS)
- [ ] Form submissions working
- [ ] Jinja2 templating working

---

## Test Execution Steps

1. **Buka terminal/command prompt**
2. **Jalankan aplikasi**: `python app.py`
3. **Buka browser**: http://localhost:5000
4. **Follow checklist di atas**
5. **Catat bug atau issues**
6. **Fix dan test lagi**

## Contoh Test Data

### Test User
- Email: test@example.com
- Password: testpass123
- Nama: Test User

### Test Bookings
- Layanan: Pesawat
- Asal: Jakarta
- Tujuan: Bali
- Tanggal: [pilih tanggal besok]
- Penumpang: 2
- Kelas: Bisnis
- Promo: TRAVEL2024

---

All tests should pass before deployment!

Last Updated: 2026
