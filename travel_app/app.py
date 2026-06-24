from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import or_
from datetime import datetime, timedelta
from functools import wraps
from werkzeug.security import generate_password_hash, check_password_hash
import re
import secrets
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///travel_agency.db'
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'your-secret-key-change-this')
db = SQLAlchemy(app)

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    nama = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(20), nullable=False, default='')
    reset_token = db.Column(db.String(100), unique=True, nullable=True)
    reset_token_expiry = db.Column(db.DateTime, nullable=True)
    gmail_id = db.Column(db.String(255), unique=True, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    bookings = db.relationship('Booking', backref='user', lazy=True, cascade='all, delete-orphan')

class Booking(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    nama = db.Column(db.String(100), nullable=False)
    layanan = db.Column(db.String(50), nullable=False)
    maskapai = db.Column(db.String(100), default='')       # khusus Pesawat
    nama_hotel = db.Column(db.String(100), default='')     # khusus Hotel
    lokasi_hotel = db.Column(db.String(100), default='')   # khusus Hotel
    asal = db.Column(db.String(100), nullable=False)
    tujuan = db.Column(db.String(100), nullable=False)
    tanggal = db.Column(db.String(20), nullable=False)
    penumpang = db.Column(db.Integer, nullable=False, default=1)
    kelas = db.Column(db.String(50), nullable=False, default='Ekonomi')
    kontak = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Float, default=0)
    status = db.Column(db.String(50), default='Menunggu Pembayaran')
    promo = db.Column(db.String(50), default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Promo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(50), unique=True, nullable=False)
    discount = db.Column(db.Float, nullable=False)
    description = db.Column(db.String(255))
    is_active = db.Column(db.Boolean, default=True)

class Review(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    layanan = db.Column(db.String(50), nullable=False)
    rating = db.Column(db.Integer, nullable=False)
    komentar = db.Column(db.Text, default='')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()
    if Promo.query.count() == 0:
        promos = [
            Promo(code='TRAVEL2024', discount=15, description='Diskon 15% untuk semua layanan'),
            Promo(code='PESAWAT20', discount=20, description='Diskon 20% khusus tiket pesawat'),
            Promo(code='LIBURAN', discount=25, description='Diskon 25% paket liburan'),
            Promo(code='STUDENT15', discount=15, description='Diskon 15% untuk pelajar'),
            Promo(code='EARLYBIRD10', discount=10, description='Diskon 10% pemesanan awal'),
        ]
        for promo in promos:
            db.session.add(promo)
        db.session.commit()

    if not User.query.filter_by(email='admin@travelgo.com').first():
        admin = User(
            email='admin@travelgo.com',
            password=generate_password_hash('admin123'),
            nama='Administrator',
            phone='081234567890'
        )
        db.session.add(admin)
        db.session.commit()
        print("Admin user created: admin@travelgo.com / admin123")

def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Silakan login terlebih dahulu', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def validate_email(email):
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

@app.template_filter('idr')
def format_idr(value):
    try:
        return f"{int(value):,}".replace(",", ".")
    except Exception:
        return value

@app.route('/')
def home():
    avg_ratings = {}
    services = ['Pesawat', 'Kereta', 'Bus', 'Hotel', 'Villa']
    for service in services:
        reviews = Review.query.filter_by(layanan=service).all()
        if reviews:
            avg_ratings[service] = round(sum(r.rating for r in reviews) / len(reviews), 1)
        else:
            avg_ratings[service] = 5.0
    return render_template('index.html', avg_ratings=avg_ratings)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email', '').lower()
        password = request.form.get('password', '')
        nama = request.form.get('nama', '')
        phone = request.form.get('phone', '')

        if not validate_email(email):
            flash('Email tidak valid', 'danger')
            return redirect(url_for('register'))

        if len(password) < 6:
            flash('Password harus minimal 6 karakter', 'danger')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Email sudah terdaftar', 'danger')
            return redirect(url_for('register'))

        user = User(
            email=email,
            password=generate_password_hash(password),
            nama=nama,
            phone=phone
        )
        db.session.add(user)
        db.session.commit()
        flash('Pendaftaran berhasil! Silakan login', 'success')
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email', '').lower()
        password = request.form.get('password', '')

        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['user_name'] = user.nama
            session['user_email'] = user.email
            flash(f'Selamat datang, {user.nama}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Email atau password salah', 'danger')
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout', 'info')
    return redirect(url_for('home'))

@app.route('/forgot-password', methods=['GET', 'POST'])
def forgot_password():
    if request.method == 'POST':
        email = request.form.get('email', '').lower()
        user = User.query.filter_by(email=email).first()
        if user:
            reset_token = secrets.token_urlsafe(32)
            user.reset_token = reset_token
            user.reset_token_expiry = datetime.utcnow() + timedelta(hours=1)
            db.session.commit()
            reset_link = url_for('reset_password', token=reset_token, _external=True)
            flash(f'Link reset password telah dikirim ke {email}. Link berlaku selama 1 jam.', 'info')
            print(f"Reset link: {reset_link}")
            return redirect(url_for('login'))
        else:
            flash('Email tidak ditemukan dalam sistem', 'danger')
    return render_template('forgot_password.html')

@app.route('/reset-password/<token>', methods=['GET', 'POST'])
def reset_password(token):
    user = User.query.filter_by(reset_token=token).first()
    if not user or not user.reset_token_expiry or user.reset_token_expiry < datetime.utcnow():
        flash('Link reset password tidak valid atau sudah expired', 'danger')
        return redirect(url_for('login'))
    if request.method == 'POST':
        password = request.form.get('password', '')
        confirm_password = request.form.get('confirm_password', '')
        if len(password) < 6:
            flash('Password harus minimal 6 karakter', 'danger')
            return redirect(url_for('reset_password', token=token))
        if password != confirm_password:
            flash('Password tidak cocok', 'danger')
            return redirect(url_for('reset_password', token=token))
        user.password = generate_password_hash(password)
        user.reset_token = None
        user.reset_token_expiry = None
        db.session.commit()
        flash('Password berhasil direset! Silakan login dengan password baru', 'success')
        return redirect(url_for('login'))
    return render_template('reset_password.html', token=token)

@app.route('/login-gmail')
def login_with_gmail():
    flash('Gmail login akan segera tersedia. Untuk saat ini, gunakan email dan password.', 'info')
    return redirect(url_for('login'))

@app.route('/dashboard')
@login_required
def dashboard():
    user = User.query.get(session['user_id'])
    bookings = user.bookings
    return render_template('dashboard.html', user=user, bookings=bookings)

@app.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    user = User.query.get(session['user_id'])
    if request.method == 'POST':
        action = request.form.get('action')

        if action == 'update_profile':
            nama = request.form.get('nama', '').strip()
            phone = request.form.get('phone', '').strip()
            if not nama:
                flash('Nama tidak boleh kosong', 'danger')
            else:
                user.nama = nama
                user.phone = phone
                session['user_name'] = nama
                db.session.commit()
                flash('Profil berhasil diperbarui', 'success')

        elif action == 'change_password':
            current_pw = request.form.get('current_password', '')
            new_pw = request.form.get('new_password', '')
            confirm_pw = request.form.get('confirm_password', '')
            if not check_password_hash(user.password, current_pw):
                flash('Password saat ini salah', 'danger')
            elif len(new_pw) < 6:
                flash('Password baru minimal 6 karakter', 'danger')
            elif new_pw != confirm_pw:
                flash('Konfirmasi password tidak cocok', 'danger')
            else:
                user.password = generate_password_hash(new_pw)
                db.session.commit()
                flash('Password berhasil diubah', 'success')

        elif action == 'delete_account':
            confirm_email = request.form.get('confirm_email', '').lower()
            if confirm_email != user.email:
                flash('Email konfirmasi tidak sesuai', 'danger')
            else:
                db.session.delete(user)
                db.session.commit()
                session.clear()
                flash('Akun Anda telah dihapus', 'info')
                return redirect(url_for('home'))

        return redirect(url_for('profile'))
    return render_template('profile.html', user=user)

@app.route('/submit', methods=['POST'])
def submit():
    if 'user_id' not in session:
        return jsonify({'error': 'Silakan login terlebih dahulu'}), 401

    nama = request.form.get('nama', '')
    layanan = request.form.get('layanan', '')
    asal = request.form.get('asal', '')
    tujuan = request.form.get('tujuan', '')
    tanggal = request.form.get('tanggal', '')
    penumpang = int(request.form.get('penumpang', 1))
    kelas = request.form.get('kelas', 'Ekonomi')
    kontak = request.form.get('kontak', '')
    maskapai = request.form.get('maskapai', '')
    nama_hotel = request.form.get('nama_hotel', '')
    lokasi_hotel = request.form.get('lokasi_hotel', '')

    if not all([nama, layanan, asal, tujuan, tanggal, kontak]):
        flash('Semua field harus diisi', 'danger')
        return redirect(url_for('home'))

    harga = calculate_price(layanan, kelas, penumpang, nama_hotel, lokasi_hotel)
    promo_code = request.form.get('promo', '')
    discount = 0
    if promo_code:
        promo = Promo.query.filter_by(code=promo_code, is_active=True).first()
        if promo:
            discount = promo.discount
            harga = harga * (1 - discount / 100)
        else:
            flash('Kode promo tidak valid', 'warning')

    new_booking = Booking(
        user_id=session['user_id'],
        nama=nama,
        layanan=layanan,
        maskapai=maskapai,
        nama_hotel=nama_hotel,
        lokasi_hotel=lokasi_hotel,
        asal=asal,
        tujuan=tujuan,
        tanggal=tanggal,
        penumpang=penumpang,
        kelas=kelas,
        kontak=kontak,
        harga=harga,
        promo=promo_code
    )
    db.session.add(new_booking)
    db.session.commit()
    return redirect(url_for('konfirmasi', id=new_booking.id))

def calculate_price(layanan, kelas, penumpang, nama_hotel='', lokasi_hotel=''):
    harga_dasar = {
        'Pesawat': {'Ekonomi': 800000, 'Bisnis': 1500000, 'VIP': 2500000},
        'Kereta':  {'Ekonomi': 200000, 'Bisnis':  400000, 'VIP':  600000},
        'Bus':     {'Ekonomi': 150000, 'Bisnis':  250000, 'VIP':  350000},
        'Villa':   {'Ekonomi': 600000, 'Bisnis': 1200000, 'VIP': 2000000},
    }

    # Harga hotel per lokasi & kelas
    harga_hotel = {
        'Jakarta':     {'Ekonomi': 450000,  'Bisnis': 900000,  'VIP': 2000000},
        'Bali':        {'Ekonomi': 600000,  'Bisnis': 1400000, 'VIP': 3500000},
        'Yogyakarta':  {'Ekonomi': 350000,  'Bisnis': 700000,  'VIP': 1500000},
        'Surabaya':    {'Ekonomi': 400000,  'Bisnis': 800000,  'VIP': 1800000},
        'Bandung':     {'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1600000},
        'Medan':       {'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1500000},
        'Makassar':    {'Ekonomi': 370000,  'Bisnis': 720000,  'VIP': 1400000},
        'Semarang':    {'Ekonomi': 350000,  'Bisnis': 680000,  'VIP': 1300000},
        'Lombok':      {'Ekonomi': 500000,  'Bisnis': 1100000, 'VIP': 2800000},
        'Labuan Bajo': {'Ekonomi': 650000,  'Bisnis': 1500000, 'VIP': 4000000},
    }

    if layanan == 'Hotel':
        lokasi = lokasi_hotel if lokasi_hotel in harga_hotel else 'Jakarta'
        base = harga_hotel[lokasi].get(kelas, 450000)
        return base * penumpang  # penumpang = jumlah malam

    return harga_dasar.get(layanan, {}).get(kelas, 0) * penumpang

@app.route('/konfirmasi/<int:id>')
@login_required
def konfirmasi(id):
    booking = Booking.query.get_or_404(id)
    if booking.user_id != session['user_id']:
        flash('Anda tidak memiliki akses ke booking ini', 'danger')
        return redirect(url_for('dashboard'))
    return render_template('konfirmasi.html', booking=booking)

@app.route('/daftar-pesanan')
@login_required
def daftar_pesanan():
    page = request.args.get('page', 1, type=int)
    layanan_filter = request.args.get('layanan', 'Semua')
    search_query = request.args.get('search', '').strip()

    query = Booking.query.filter_by(user_id=session['user_id'])
    if layanan_filter and layanan_filter != 'Semua':
        query = query.filter_by(layanan=layanan_filter)
    if search_query:
        like = f"%{search_query}%"
        query = query.filter(
            or_(
                Booking.asal.ilike(like),
                Booking.tujuan.ilike(like),
                Booking.nama.ilike(like)
            )
        )

    pesanan = query.order_by(Booking.id.desc()).paginate(page=page, per_page=10)
    return render_template(
        'daftar.html',
        pesanan=pesanan,
        layanan_filter=layanan_filter,
        search_query=search_query,
    )

@app.route('/hapus/<int:id>')
@login_required
def hapus_pesanan(id):
    pesanan = Booking.query.get_or_404(id)
    if pesanan.user_id != session['user_id']:
        flash('Anda tidak memiliki akses', 'danger')
        return redirect(url_for('dashboard'))
    db.session.delete(pesanan)
    db.session.commit()
    flash('Pesanan telah dihapus', 'info')
    return redirect(url_for('daftar_pesanan'))

@app.route('/check-promo/<code>')
def check_promo(code):
    promo = Promo.query.filter_by(code=code, is_active=True).first()
    if promo:
        return jsonify({'valid': True, 'discount': promo.discount})
    return jsonify({'valid': False})

@app.route('/harga-hotel')
def harga_hotel_api():
    harga_hotel = {
        'Jakarta':     {'Ekonomi': 450000,  'Bisnis': 900000,  'VIP': 2000000},
        'Bali':        {'Ekonomi': 600000,  'Bisnis': 1400000, 'VIP': 3500000},
        'Yogyakarta':  {'Ekonomi': 350000,  'Bisnis': 700000,  'VIP': 1500000},
        'Surabaya':    {'Ekonomi': 400000,  'Bisnis': 800000,  'VIP': 1800000},
        'Bandung':     {'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1600000},
        'Medan':       {'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1500000},
        'Makassar':    {'Ekonomi': 370000,  'Bisnis': 720000,  'VIP': 1400000},
        'Semarang':    {'Ekonomi': 350000,  'Bisnis': 680000,  'VIP': 1300000},
        'Lombok':      {'Ekonomi': 500000,  'Bisnis': 1100000, 'VIP': 2800000},
        'Labuan Bajo': {'Ekonomi': 650000,  'Bisnis': 1500000, 'VIP': 4000000},
    }
    return jsonify(harga_hotel)

@app.route('/review/<int:booking_id>', methods=['GET', 'POST'])
@login_required
def review(booking_id):
    booking = Booking.query.get_or_404(booking_id)
    if booking.user_id != session['user_id']:
        flash('Anda tidak memiliki akses', 'danger')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        rating = request.form.get('rating', 5, type=int)
        komentar = request.form.get('komentar', '')

        new_review = Review(
            user_id=session['user_id'],
            layanan=booking.layanan,
            rating=rating,
            komentar=komentar
        )
        db.session.add(new_review)
        db.session.commit()
        flash('Review berhasil disimpan', 'success')
        return redirect(url_for('dashboard'))

    return render_template('review.html', booking=booking)

@app.route('/admin')
@login_required
def admin_dashboard():
    user = User.query.get(session['user_id'])
    admin_emails = ['admin@travelgo.com']
    if user.email not in admin_emails:
        flash('Anda tidak memiliki akses admin', 'danger')
        return redirect(url_for('dashboard'))

    total_users = User.query.count()
    total_bookings = Booking.query.count()
    total_revenue = db.session.query(db.func.sum(Booking.harga)).scalar() or 0
    recent_bookings = Booking.query.order_by(Booking.created_at.desc()).limit(10).all()

    return render_template('admin.html',
                         total_users=total_users,
                         total_bookings=total_bookings,
                         total_revenue=total_revenue,
                         recent_bookings=recent_bookings)

@app.route('/admin/promo', methods=['GET', 'POST'])
@login_required
def admin_promo():
    user = User.query.get(session['user_id'])
    admin_emails = ['admin@travelgo.com']
    if user.email not in admin_emails:
        flash('Anda tidak memiliki akses admin', 'danger')
        return redirect(url_for('dashboard'))

    if request.method == 'POST':
        code = request.form.get('code', '').upper()
        discount = float(request.form.get('discount', 0))
        description = request.form.get('description', '')

        if Promo.query.filter_by(code=code).first():
            flash('Kode promo sudah ada', 'danger')
        else:
            promo = Promo(code=code, discount=discount, description=description)
            db.session.add(promo)
            db.session.commit()
            flash('Promo berhasil ditambahkan', 'success')

    promos = Promo.query.all()
    return render_template('admin_promo.html', promos=promos)

@app.route('/admin/promo/delete/<int:id>')
@login_required
def delete_promo(id):
    user = User.query.get(session['user_id'])
    admin_emails = ['admin@travelgo.com']
    if user.email not in admin_emails:
        return jsonify({'error': 'Unauthorized'}), 403

    promo = Promo.query.get_or_404(id)
    db.session.delete(promo)
    db.session.commit()
    flash('Promo dihapus', 'info')
    return redirect(url_for('admin_promo'))

if __name__ == '__main__':
    app.run(debug=True)
