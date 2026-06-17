import streamlit as st

# ==========================================
# KONFIGURASI HALAMAN WEB
# ==========================================
st.set_page_config(
    page_title="Sistem Pakar Arsitektur",
    page_icon="🏗️",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS untuk mempercantik tampilan
st.markdown("""
    <style>
    .main-title {
        font-size: 2.2rem;
        font-weight: 700;
        color: #2C3E50;
        text-align: center;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        font-size: 1.1rem;
        color: #7F8C8D;
        text-align: center;
        margin-bottom: 2rem;
    }
    .section-title {
        font-size: 1.3rem;
        color: #2C3E50;
        border-bottom: 2px solid #3498DB;
        padding-bottom: 5px;
        margin-top: 1.5rem;
        margin-bottom: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header Website
st.markdown('<div class="main-title">🏗️ SISTEM PAKAR ARSITEKTUR</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Pemilihan Material, Struktur & Desain Bangunan</div>', unsafe_allow_html=True)
st.write("---")

# ==========================================
# INPUT PARAMETER DESAIN (KIRI / FORM)
# ==========================================
st.markdown('<div class="section-title">📋 Parameter Desain Bangunan</div>', unsafe_allow_html=True)

# Membuat tata letak 2 kolom agar input terlihat rapi dan tidak terlalu panjang ke bawah
col1, col2 = st.columns(2)

with col1:
    jenis = st.selectbox(
        "Jenis Bangunan", 
        ["Rumah Tinggal", "Ruko", "Rusunawa", "Perkantoran", "Sekolah"]
    )
    
    anggaran = st.selectbox(
        "Anggaran Proyek", 
        ["Rendah", "Sedang", "Tinggi"],
        index=1 # Default: Sedang
    )
    
    iklim = st.selectbox(
        "Kondisi Iklim (+ Angin)", 
        ["Panas Terik", "Hujan Tinggi", "Angin Kencang", "Normal"],
        index=3 # Default: Normal
    )

with col2:
    tanah = st.selectbox(
        "Daya Dukung Tanah", 
        ["Keras", "Sedang", "Lunak"],
        index=1 # Default: Sedang
    )
    
    # Input Angka untuk Lantai (Bisa diketik bebas atau klik tombol +/-)
    lantai = st.number_input(
        "Jumlah Lantai (Ketik Bebas)", 
        min_value=1, 
        max_value=100, 
        value=1, 
        step=1
    )
    
    prioritas = st.selectbox(
        "Prioritas Desain", 
        ["Hemat Biaya", "Kuat dan Tahan Lama", "Ramah Lingkungan", "Estetika Tinggi"],
        index=1 # Default: Kuat dan Tahan Lama
    )

# Ventilasi ditaruh di bawah kolom penuh
ventilasi = st.selectbox(
    "Kebutuhan Ventilasi", 
    ["Rendah", "Sedang", "Tinggi"],
    index=1 # Default: Sedang
)

st.write("") # Jarak kosong

# Tombol Proses dan Reset
col_btn1, col_btn2 = st.columns([4, 1])
with col_btn1:
    proses_tombol = st.button("⚡ PROSES ANALISIS", type="primary", use_container_width=True)
with col_btn2:
    reset_tombol = st.button("↻ RESET", use_container_width=True)

if reset_tombol:
    # Memicu reload halaman untuk mereset seluruh state input ke semula
    st.rerun()

# ==========================================
# EKSEKUSI LOGIKA SISTEM PAKAR
# ==========================================
if proses_tombol:
    rekomendasi = []
    penjelasan = []

    # --- RULES PONDASI (Logika Revisi 100% Akurat) ---
    if lantai >= 4:
        rekomendasi.append("Pondasi : Tiang Pancang (Bore Pile) / Raft Foundation")
        penjelasan.append(f"Bangunan {lantai} lantai menghasilkan beban vertikal yang sangat besar. Mutlak memerlukan pondasi dalam (seperti Bore Pile) untuk mencapai lapisan tanah keras yang dalam dan menghindari kegagalan struktur.")
    elif lantai >= 2: # Untuk 2-3 lantai
        if tanah == "Lunak":
            rekomendasi.append("Pondasi : Minipile / Tiang Pancang Skala Kecil")
            penjelasan.append(f"Untuk bangunan {lantai} lantai di tanah lunak, pondasi dalam seperti Minipile diperlukan untuk memindahkan beban langsung ke lapisan tanah keras di bawahnya.")
        else: # Tanah Sedang/Keras
            rekomendasi.append("Pondasi : Foot Plate (Cakar Ayam) + Sloof Beton Kuat")
            penjelasan.append(f"Untuk bangunan {lantai} lantai pada tanah sedang/keras, kombinasi pondasi tapak (Foot Plate) pada kolom utama sudah cukup kuat dan stabil menahan beban.")
    else: # Untuk 1 lantai
        if tanah == "Lunak":
            rekomendasi.append("Pondasi : Foot Plate Lebar / Cerucuk Kayu/Bambu")
            penjelasan.append("Meskipun 1 lantai, kondisi tanah lunak memerlukan tapak (foot plate) yang lebih lebar atau sistem cerucuk agar bangunan tidak amblas.")
        elif tanah == "Sedang":
            rekomendasi.append("Pondasi : Batu Kali / Menerus + Foot Plate (Opsional)")
            penjelasan.append("Pondasi batu kali bisa digunakan, namun sangat disarankan menambahkan beberapa titik foot plate di kolom sudut untuk keamanan ekstra.")
        else: # Tanah Keras
            rekomendasi.append("Pondasi : Batu Kali / Menerus")
            penjelasan.append("Tanah keras memiliki daya dukung sangat baik. Pondasi menerus batu kali sangat ideal, kuat, dan paling ekonomis untuk bangunan 1 lantai.")

    # --- RULES STRUKTUR ---
    if lantai >= 3:
        rekomendasi.append("Struktur : Beton Bertulang Utama / Baja Berat (WF)")
        penjelasan.append(f"Struktur beton bertulang dimensi besar atau baja WF wajib digunakan untuk menahan beban gaya geser dan momen pada bangunan {lantai} lantai.")
    elif prioritas == "Hemat Biaya":
        rekomendasi.append("Struktur : Baja Ringan Terintegrasi / Bata Interlock")
        penjelasan.append("Sistem struktur modern yang menekan biaya material dan menghemat waktu pengerjaan (cocok untuk bangunan rendah).")
    else:
        rekomendasi.append("Struktur : Beton Bertulang Standar")
        penjelasan.append("Beton bertulang standar (kolom praktis & utama) memberikan durabilitas tinggi untuk jangka panjang.")

    # --- RULES DINDING ---
    if anggaran == "Rendah":
        rekomendasi.append("Dinding : Bata Merah / Batako")
        penjelasan.append("Material dinding ini sangat mudah didapat di pasaran dan biaya pembelian materialnya paling terjangkau.")
    elif anggaran == "Sedang":
        rekomendasi.append("Dinding : Bata Ringan (Hebel)")
        penjelasan.append("Bata ringan mempercepat konstruksi dan secara signifikan mengurangi beban mati (dead load) struktur bangunan.")
    else:
        rekomendasi.append("Dinding : Panel Pracetak / Kaca Tempered / Bata Tempel Premium")
        penjelasan.append("Material premium yang presisi tinggi dan memberikan ekspresi estetika arsitektur yang mewah.")

    # --- RULES ATAP (TERMASUK KONDISI ANGIN KENCANG) ---
    if lantai >= 4:
        rekomendasi.append("Atap : Dak Beton (Flat Roof)")
        penjelasan.append(f"Untuk bangunan setinggi {lantai} lantai, atap dak beton paling aman dari terpaan angin kencang di elevasi tinggi dan bisa dimanfaatkan sebagai area rooftop.")
    elif iklim == "Hujan Tinggi":
        rekomendasi.append("Atap : Atap UPVC / Genteng Metal Lapis Pasir")
        penjelasan.append("Bahan ini meminimalisir risiko tampias air, dan lapisan pasir/upvc sangat ampuh meredam suara berisik rintik hujan.")
    elif iklim == "Panas Terik":
        rekomendasi.append("Atap : Genteng Keramik / Tanah Liat")
        penjelasan.append("Massa termal genteng ini sangat lambat menghantarkan panas, sehingga suhu ruang di bawahnya tetap sejuk.")
    elif iklim == "Angin Kencang":
        rekomendasi.append("Atap : Dak Beton / Genteng Aspal (Bitumen)")
        penjelasan.append("Bitumen menempel sangat solid pada multiplek, tidak mudah terbang atau bergeser saat diterjang angin badai/kencang.")
    else:
        rekomendasi.append("Atap : Genteng Beton")
        penjelasan.append("Memberikan visual yang solid dan modern dengan daya tahan tinggi terhadap kondisi cuaca normal.")

    # --- RULES VENTILASI ---
    if ventilasi == "Tinggi":
        rekomendasi.append("Ventilasi : Cross Ventilation & Roster Terintegrasi")
        penjelasan.append("Memaksimalkan aliran udara alami masuk dan keluar, efektif membuang udara panas dari dalam ruangan.")
    elif ventilasi == "Sedang":
        rekomendasi.append("Ventilasi : Jendela Jalusi / Vent Block (Terukur)")
        penjelasan.append("Sirkulasi udara cukup memadai sekaligus menjaga privasi visual ke area dalam bangunan.")
    else:
        rekomendasi.append("Ventilasi : Bukaan Standar / Jendela Mati (Fix Glass)")
        penjelasan.append("Sangat cocok untuk ruangan tertutup yang nantinya akan menggunakan AC secara penuh.")

    # ==========================================
    # OUTPUT HASIL REKOMENDASI (TAMPILAN WEB)
    # ==========================================
    st.write("---")
    st.markdown('<div class="section-title">📊 Laporan Hasil Keputusan Pakar</div>', unsafe_allow_html=True)
    
    # Menampilkan Rekomendasi Material (Card Hijau)
    st.success("🟢 REKOMENDASI MATERIAL & SISTEM UTAMA")
    for item in rekomendasi:
        st.markdown(f"**✓ {item}**")
        
    st.write("")
    
    # Menampilkan Penjelasan Teknis (Card Biru)
    st.info("🔵 DETAIL & ALASAN TEKNIS ARSITEKTURAL")
    for i, item in enumerate(penjelasan):
        st.markdown(f"**[{i+1}]** {item}")