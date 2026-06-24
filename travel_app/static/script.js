document.addEventListener('DOMContentLoaded', () => {

  // ─── Data hotel per kota ──────────────────────────────────────────────────
  const HOTELS = {
    'Jakarta': [
      { nama: 'Hotel Indonesia Kempinski', bintang: 5 },
      { nama: 'The Westin Jakarta',        bintang: 5 },
      { nama: 'Grand Hyatt Jakarta',       bintang: 5 },
      { nama: 'Ibis Jakarta Senen',        bintang: 3 },
      { nama: 'Fave Hotel Jakarta',        bintang: 3 },
    ],
    'Bali': [
      { nama: 'The Mulia Bali',            bintang: 5 },
      { nama: 'Four Seasons Resort Bali',  bintang: 5 },
      { nama: 'Seminyak Beach Resort',     bintang: 4 },
      { nama: 'Kuta Central Park Hotel',   bintang: 3 },
      { nama: 'Ibis Bali Kuta',            bintang: 3 },
    ],
    'Yogyakarta': [
      { nama: 'Royal Ambarrukmo Yogyakarta', bintang: 5 },
      { nama: 'Sheraton Mustika Yogyakarta', bintang: 5 },
      { nama: 'Hyatt Regency Yogyakarta',    bintang: 5 },
      { nama: 'Ibis Yogyakarta Malioboro',   bintang: 3 },
      { nama: 'Hotel Tentrem Yogyakarta',    bintang: 5 },
    ],
    'Surabaya': [
      { nama: 'JW Marriott Surabaya',      bintang: 5 },
      { nama: 'Shangri-La Surabaya',       bintang: 5 },
      { nama: 'Mercure Surabaya',          bintang: 4 },
      { nama: 'Fave Hotel Surabaya',       bintang: 3 },
      { nama: 'Ibis Surabaya City Center', bintang: 3 },
    ],
    'Bandung': [
      { nama: 'Trans Luxury Hotel Bandung', bintang: 5 },
      { nama: 'Padma Hotel Bandung',        bintang: 5 },
      { nama: 'Savoy Homann Bidakara',      bintang: 4 },
      { nama: 'Ibis Bandung Trans Studio',  bintang: 3 },
      { nama: 'Hotel Santika Bandung',      bintang: 4 },
    ],
    'Medan': [
      { nama: 'JW Marriott Medan',         bintang: 5 },
      { nama: 'Grand Mercure Medan',       bintang: 5 },
      { nama: 'Aryaduta Medan',            bintang: 4 },
      { nama: 'Ibis Medan',                bintang: 3 },
      { nama: 'Hotel Santika Premiere Medan', bintang: 4 },
    ],
    'Makassar': [
      { nama: 'Claro Makassar',            bintang: 5 },
      { nama: 'Aryaduta Makassar',         bintang: 5 },
      { nama: 'Swiss-Belhotel Makassar',   bintang: 4 },
      { nama: 'Ibis Makassar City Center', bintang: 3 },
      { nama: 'Mercure Makassar',          bintang: 4 },
    ],
    'Semarang': [
      { nama: 'Gumaya Tower Hotel',        bintang: 5 },
      { nama: 'Quest Hotel Semarang',      bintang: 4 },
      { nama: 'Novotel Semarang',          bintang: 4 },
      { nama: 'Ibis Semarang Simpang Lima',bintang: 3 },
      { nama: 'Hotel Santika Semarang',    bintang: 4 },
    ],
    'Lombok': [
      { nama: 'The Lombok Lodge',          bintang: 5 },
      { nama: 'Katamaran Resort Lombok',   bintang: 5 },
      { nama: 'Qunci Villas Lombok',       bintang: 4 },
      { nama: 'Fave Hotel Mataram Lombok', bintang: 3 },
      { nama: 'Sheraton Senggigi Lombok',  bintang: 5 },
    ],
    'Labuan Bajo': [
      { nama: 'Ayana Komodo Resort',       bintang: 5 },
      { nama: 'Sudamala Resort Labuan Bajo', bintang: 5 },
      { nama: 'Plataran Komodo Resort',    bintang: 5 },
      { nama: 'Golo Mori Estate',          bintang: 5 },
      { nama: 'Lako Di\'a Boutique Hotel', bintang: 4 },
    ],
  };

  // Harga hotel per lokasi & kelas (harus sama dengan backend)
  const HOTEL_PRICES = {
    'Jakarta':     { 'Ekonomi': 450000,  'Bisnis': 900000,  'VIP': 2000000 },
    'Bali':        { 'Ekonomi': 600000,  'Bisnis': 1400000, 'VIP': 3500000 },
    'Yogyakarta':  { 'Ekonomi': 350000,  'Bisnis': 700000,  'VIP': 1500000 },
    'Surabaya':    { 'Ekonomi': 400000,  'Bisnis': 800000,  'VIP': 1800000 },
    'Bandung':     { 'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1600000 },
    'Medan':       { 'Ekonomi': 380000,  'Bisnis': 750000,  'VIP': 1500000 },
    'Makassar':    { 'Ekonomi': 370000,  'Bisnis': 720000,  'VIP': 1400000 },
    'Semarang':    { 'Ekonomi': 350000,  'Bisnis': 680000,  'VIP': 1300000 },
    'Lombok':      { 'Ekonomi': 500000,  'Bisnis': 1100000, 'VIP': 2800000 },
    'Labuan Bajo': { 'Ekonomi': 650000,  'Bisnis': 1500000, 'VIP': 4000000 },
  };

  // Harga tiket non-hotel
  const PRICES = {
    'Pesawat': { 'Ekonomi': 800000,  'Bisnis': 1500000, 'VIP': 2500000 },
    'Kereta':  { 'Ekonomi': 200000,  'Bisnis': 400000,  'VIP': 600000  },
    'Bus':     { 'Ekonomi': 150000,  'Bisnis': 250000,  'VIP': 350000  },
    'Villa':   { 'Ekonomi': 600000,  'Bisnis': 1200000, 'VIP': 2000000 },
  };

  // ─── Elemen form ─────────────────────────────────────────────────────────
  const serviceButtons  = document.querySelectorAll('.service-pill');
  const layananSelect   = document.querySelector('select[name="layanan"]');
  const kelasSelect     = document.getElementById('kelasSelect') || document.querySelector('select[name="kelas"]');
  const penumpangSelect = document.querySelector('select[name="penumpang"]');
  const pricePreview    = document.getElementById('pricePreview');

  const fieldMaskapai   = document.getElementById('fieldMaskapai');
  const maskapaiSelect  = document.getElementById('maskapaiSelect');
  const fieldHotel      = document.getElementById('fieldHotel');
  const lokasiHotel     = document.getElementById('lokasiHotelSelect');
  const namaHotel       = document.getElementById('namaHotelSelect');
  const hotelPriceInfo  = document.getElementById('hotelPriceInfo');

  const labelAsal      = document.getElementById('labelAsal');
  const labelTujuan    = document.getElementById('labelTujuan');
  const labelPenumpang = document.getElementById('labelPenumpang');
  const labelTanggal   = document.getElementById('labelTanggal');

  // ─── Sync service pills ↔ layanan select ─────────────────────────────────
  function setLayanan(val) {
    if (layananSelect) layananSelect.value = val;
    serviceButtons.forEach((b) => b.classList.toggle('active', b.dataset.service === val));
    updateDynamicFields(val);
    updatePricePreview();
  }

  serviceButtons.forEach((btn) => {
    btn.addEventListener('click', () => setLayanan(btn.dataset.service));
  });

  if (layananSelect) {
    layananSelect.addEventListener('change', () => setLayanan(layananSelect.value));
    // init on load
    updateDynamicFields(layananSelect.value);
  }

  // ─── Show/hide fields based on layanan ───────────────────────────────────
  function updateDynamicFields(layanan) {
    if (!fieldMaskapai || !fieldHotel) return;

    const isHotel   = layanan === 'Hotel';
    const isPesawat = layanan === 'Pesawat';

    fieldMaskapai.style.display = isPesawat ? 'block' : 'none';
    if (maskapaiSelect) maskapaiSelect.required = isPesawat;

    fieldHotel.style.display = isHotel ? 'block' : 'none';

    // Ubah label sesuai layanan
    if (labelAsal)      labelAsal.textContent      = isHotel ? 'Kota Asal' : 'Asal';
    if (labelTujuan)    labelTujuan.textContent    = isHotel ? 'Kota / Area Hotel' : 'Tujuan';
    if (labelPenumpang) labelPenumpang.textContent = isHotel ? 'Jumlah Malam' : 'Penumpang';
    if (labelTanggal)   labelTanggal.textContent   = isHotel ? 'Tanggal Check-in' : 'Tanggal';
  }

  // ─── Populate nama hotel saat lokasi dipilih ─────────────────────────────
  if (lokasiHotel) {
    lokasiHotel.addEventListener('change', () => {
      const lokasi = lokasiHotel.value;
      if (!namaHotel) return;

      namaHotel.innerHTML = '<option value="">-- Pilih Hotel --</option>';
      if (lokasi && HOTELS[lokasi]) {
        HOTELS[lokasi].forEach((h) => {
          const stars = '★'.repeat(h.bintang) + '☆'.repeat(5 - h.bintang);
          const opt = document.createElement('option');
          opt.value = h.nama;
          opt.textContent = `${h.nama} ${stars}`;
          namaHotel.appendChild(opt);
        });
      }
      updateHotelPriceInfo();
      updatePricePreview();
    });
  }

  // ─── Info harga hotel per kota ────────────────────────────────────────────
  function updateHotelPriceInfo() {
    if (!hotelPriceInfo || !lokasiHotel) return;
    const lokasi = lokasiHotel.value;
    if (!lokasi || !HOTEL_PRICES[lokasi]) {
      hotelPriceInfo.style.display = 'none';
      return;
    }
    const h = HOTEL_PRICES[lokasi];
    hotelPriceInfo.innerHTML =
      '<div class="d-flex gap-2 flex-wrap">' +
      `<span class="badge" style="background:rgba(95,61,196,0.1);color:var(--primary);border:1px solid rgba(95,61,196,0.3);padding:0.4rem 0.8rem">Ekonomi: Rp ${h['Ekonomi'].toLocaleString('id-ID')}/malam</span>` +
      `<span class="badge" style="background:rgba(255,140,0,0.1);color:#b36200;border:1px solid rgba(255,140,0,0.3);padding:0.4rem 0.8rem">Bisnis: Rp ${h['Bisnis'].toLocaleString('id-ID')}/malam</span>` +
      `<span class="badge" style="background:rgba(25,135,84,0.1);color:#0d6639;border:1px solid rgba(25,135,84,0.3);padding:0.4rem 0.8rem">VIP: Rp ${h['VIP'].toLocaleString('id-ID')}/malam</span>` +
      '</div>';
    hotelPriceInfo.style.display = 'block';
  }

  if (kelasSelect) kelasSelect.addEventListener('change', () => { updateHotelPriceInfo(); updatePricePreview(); });
  if (lokasiHotel) lokasiHotel.addEventListener('change', updateHotelPriceInfo);

  // ─── Real-time price preview ──────────────────────────────────────────────
  function updatePricePreview() {
    if (!pricePreview || !layananSelect) return;
    const layanan   = layananSelect.value;
    const kelas     = kelasSelect ? kelasSelect.value : 'Ekonomi';
    const penumpang = parseInt(penumpangSelect ? penumpangSelect.value : 1) || 1;

    let base = 0;
    if (layanan === 'Hotel') {
      const lokasi = lokasiHotel ? lokasiHotel.value : '';
      base = lokasi && HOTEL_PRICES[lokasi] ? (HOTEL_PRICES[lokasi][kelas] || 0) : 0;
    } else {
      base = (PRICES[layanan] || {})[kelas] || 0;
    }

    const total = base * penumpang;
    if (total > 0) {
      const satuanLabel = layanan === 'Hotel' ? 'malam' : 'orang';
      pricePreview.innerHTML =
        `Estimasi: <strong>Rp ${total.toLocaleString('id-ID')}</strong>` +
        ` <span class="text-muted small">(${penumpang} ${satuanLabel} × Rp ${base.toLocaleString('id-ID')})</span>`;
      pricePreview.style.display = 'block';
    } else {
      pricePreview.style.display = 'none';
    }
  }

  if (penumpangSelect) penumpangSelect.addEventListener('change', updatePricePreview);
  updatePricePreview();

  // ─── Promo code check ─────────────────────────────────────────────────────
  const checkPromoBtn = document.getElementById('checkPromo');
  const promoInput    = document.getElementById('promoInput');
  const promoInfo     = document.getElementById('promoInfo');

  if (checkPromoBtn) {
    checkPromoBtn.addEventListener('click', () => {
      const code = promoInput.value.trim().toUpperCase();
      if (!code) { showToast('Masukkan kode promo terlebih dahulu', 'warning'); return; }

      checkPromoBtn.disabled = true;
      checkPromoBtn.innerHTML = '<span class="spinner"></span>';

      fetch(`/check-promo/${code}`)
        .then((r) => r.json())
        .then((data) => {
          if (data.valid) {
            promoInfo.textContent = `✓ Diskon ${data.discount}% berhasil diterapkan!`;
            promoInfo.className   = 'alert alert-success mb-3';
            promoInfo.style.display = 'block';
            showToast(`Promo ${code}: hemat ${data.discount}%`, 'success');
          } else {
            promoInfo.textContent = '✗ Kode promo tidak valid atau sudah habis';
            promoInfo.className   = 'alert alert-danger mb-3';
            promoInfo.style.display = 'block';
            showToast('Kode promo tidak valid', 'danger');
          }
        })
        .catch(() => showToast('Gagal memeriksa promo', 'danger'))
        .finally(() => {
          checkPromoBtn.disabled = false;
          checkPromoBtn.innerHTML = 'Cek';
        });
    });

    if (promoInput) {
      promoInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') { e.preventDefault(); checkPromoBtn.click(); }
      });
    }
  }

  // ─── Rating stars ─────────────────────────────────────────────────────────
  const ratingBtns  = document.querySelectorAll('.rating-btn');
  const ratingValue = document.getElementById('ratingValue');

  ratingBtns.forEach((btn) => {
    btn.addEventListener('mouseover', () => highlightStars(btn.dataset.rating));
    btn.addEventListener('mouseleave', () => highlightStars(ratingValue ? ratingValue.value : 0));
    btn.addEventListener('click', () => {
      if (ratingValue) ratingValue.value = btn.dataset.rating;
      highlightStars(btn.dataset.rating);
    });
  });

  function highlightStars(rating) {
    ratingBtns.forEach((b) => b.classList.toggle('active', parseInt(b.dataset.rating) <= parseInt(rating)));
  }

  // ─── Booking form: loading state on submit ────────────────────────────────
  const bookingForm = document.getElementById('booking');
  if (bookingForm) {
    bookingForm.addEventListener('submit', (e) => {
      // Validasi maskapai jika pesawat
      const layanan = layananSelect ? layananSelect.value : '';
      if (layanan === 'Pesawat' && maskapaiSelect && !maskapaiSelect.value) {
        e.preventDefault();
        showToast('Pilih maskapai terlebih dahulu', 'warning');
        maskapaiSelect.focus();
        return;
      }
      if (layanan === 'Hotel' && lokasiHotel && !lokasiHotel.value) {
        e.preventDefault();
        showToast('Pilih lokasi hotel terlebih dahulu', 'warning');
        lokasiHotel.focus();
        return;
      }
      const submitBtn = bookingForm.querySelector('[type="submit"]');
      if (submitBtn) {
        submitBtn.disabled = true;
        submitBtn.innerHTML = '<span class="spinner me-2"></span>Memproses...';
      }
    });
  }

  // ─── Logout confirmation ──────────────────────────────────────────────────
  document.querySelectorAll('a[href*="logout"], #logoutBtn').forEach((el) => {
    el.addEventListener('click', (e) => {
      if (!confirm('Yakin ingin logout?')) e.preventDefault();
    });
  });

  // ─── Counter animation ────────────────────────────────────────────────────
  document.querySelectorAll('.counter').forEach((el) => {
    const target = parseInt(el.dataset.target) || 0;
    if (target === 0) { el.textContent = '0'; return; }
    let current = 0;
    const step  = Math.ceil(target / 30);
    const timer = setInterval(() => {
      current = Math.min(current + step, target);
      el.textContent = current.toLocaleString('id-ID');
      if (current >= target) clearInterval(timer);
    }, 30);
  });

  // ─── Auto-dismiss alerts after 5s ────────────────────────────────────────
  document.querySelectorAll('.alert.alert-dismissible').forEach((alert) => {
    setTimeout(() => {
      try { bootstrap.Alert.getOrCreateInstance(alert).close(); } catch (_) {}
    }, 5000);
  });

  // ─── Toast helper ─────────────────────────────────────────────────────────
  function showToast(message, type = 'success') {
    let container = document.getElementById('toastContainer');
    if (!container) {
      container = document.createElement('div');
      container.id = 'toastContainer';
      container.style.cssText = 'position:fixed;top:1.25rem;right:1.25rem;z-index:9999;display:flex;flex-direction:column;gap:0.5rem;pointer-events:none;';
      document.body.appendChild(container);
    }
    const colors = { success: '#198754', danger: '#dc3545', warning: '#e67e00', info: '#0d6efd' };
    const icons  = { success: '✓', danger: '✗', warning: '⚠', info: 'ℹ' };
    const toast  = document.createElement('div');
    toast.style.cssText = `
      background:white;border-radius:12px;padding:0.875rem 1.25rem;
      box-shadow:0 8px 30px rgba(0,0,0,0.14);display:flex;align-items:center;gap:0.75rem;
      min-width:260px;max-width:340px;border-left:4px solid ${colors[type] || colors.info};
      animation:slideInRight 0.3s ease;font-size:0.875rem;pointer-events:all;
    `;
    toast.innerHTML = `<span style="color:${colors[type]};font-size:1rem;font-weight:700">${icons[type] || 'ℹ'}</span><span>${message}</span>`;
    container.appendChild(toast);
    setTimeout(() => {
      toast.style.animation = 'slideOutRight 0.3s ease forwards';
      setTimeout(() => toast.remove(), 300);
    }, 3500);
  }

  window.showToast = showToast;
});
