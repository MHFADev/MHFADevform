import streamlit as st
from datetime import datetime
import base64
import os
from database import insert_order, update_uploaded_files, mark_discord_notified
from email_service import send_order_confirmation_email, send_admin_notification
from discord_service import send_discord_order_notification
from init_database import init_database
from svg_icons import get_icon
from form_options import (
    get_design_options,
    get_feature_options,
    get_animation_options,
    get_layout_options,
    get_color_theme_options
)

st.set_page_config(
    page_title="MHFADev - Jasa Pembuatan Website",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

if 'db_initialized' not in st.session_state:
    try:
        init_database()
        st.session_state.db_initialized = True
    except Exception as e:
        st.error(f"⚠️ **Database tidak terhubung!** Pastikan DATABASE_URL sudah dikonfigurasi di Streamlit Secrets.")
        st.error(f"Detail error: {str(e)}")
        st.info("💡 **Cara setup database di Streamlit Cloud:**\n1. Buka Settings > Secrets\n2. Tambahkan: `DATABASE_URL = 'your_postgres_url'`\n3. Restart aplikasi")
        st.session_state.db_initialized = False
        st.stop()

custom_css = """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    * {
        font-family: 'Poppins', sans-serif;
    }
    
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        background-attachment: fixed;
    }
    
    .main-header {
        text-align: center;
        padding: 2rem 0;
        margin-bottom: 2rem;
        animation: fadeInDown 0.8s ease-in-out;
    }
    
    .main-header h1 {
        font-size: 3.5rem;
        font-weight: 700;
        background: linear-gradient(120deg, #00f2fe 0%, #4facfe 50%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
        text-shadow: 0 0 30px rgba(79, 172, 254, 0.5);
        animation: glow 2s ease-in-out infinite alternate;
    }
    
    .main-header p {
        font-size: 1.2rem;
        color: #b8b8d1;
        font-weight: 300;
    }
    
    @keyframes glow {
        from {
            filter: drop-shadow(0 0 10px rgba(79, 172, 254, 0.5));
        }
        to {
            filter: drop-shadow(0 0 20px rgba(79, 172, 254, 0.8));
        }
    }
    
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .form-container {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 2.5rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 2rem;
        animation: fadeInUp 0.8s ease-in-out;
    }
    
    .section-title {
        font-size: 1.5rem;
        font-weight: 600;
        color: #00f2fe;
        margin-bottom: 1.5rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid rgba(79, 172, 254, 0.3);
        display: flex;
        align-items: center;
        gap: 10px;
    }
    
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea,
    .stSelectbox > div > div > select {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(79, 172, 254, 0.3) !important;
        border-radius: 10px !important;
        color: #ffffff !important;
        padding: 12px !important;
        transition: all 0.3s ease !important;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus,
    .stSelectbox > div > div > select:focus {
        border-color: #00f2fe !important;
        box-shadow: 0 0 15px rgba(79, 172, 254, 0.4) !important;
        transform: scale(1.02);
    }
    
    .stTextInput label,
    .stTextArea label,
    .stSelectbox label,
    .stMultiSelect label,
    .stCheckbox label,
    .stRadio label {
        color: #b8b8d1 !important;
        font-weight: 500 !important;
        font-size: 1rem !important;
    }
    
    .stButton > button {
        background: linear-gradient(120deg, #4facfe 0%, #00f2fe 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2.5rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 5px 15px rgba(79, 172, 254, 0.4) !important;
        width: 100% !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 8px 25px rgba(79, 172, 254, 0.6) !important;
    }
    
    .payment-card {
        background: rgba(255, 255, 255, 0.08);
        border: 2px solid rgba(79, 172, 254, 0.3);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        margin: 10px 0;
    }
    
    .payment-card:hover {
        transform: translateY(-5px);
        border-color: #00f2fe;
        box-shadow: 0 5px 20px rgba(79, 172, 254, 0.4);
        background: rgba(255, 255, 255, 0.12);
    }
    
    .payment-card.selected {
        border-color: #00f2fe;
        background: rgba(79, 172, 254, 0.15);
        box-shadow: 0 0 20px rgba(79, 172, 254, 0.5);
    }
    
    .payment-icon {
        font-size: 3rem;
        margin-bottom: 0.5rem;
    }
    
    .payment-name {
        color: #ffffff;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .summary-box {
        background: linear-gradient(135deg, rgba(79, 172, 254, 0.1) 0%, rgba(0, 242, 254, 0.1) 100%);
        border: 2px solid rgba(79, 172, 254, 0.4);
        border-radius: 15px;
        padding: 2rem;
        margin: 1.5rem 0;
        animation: fadeInUp 0.5s ease-in-out;
    }
    
    .summary-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #00f2fe;
        margin-bottom: 1.5rem;
        text-align: center;
    }
    
    .summary-item {
        display: flex;
        justify-content: space-between;
        padding: 0.8rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .summary-label {
        color: #b8b8d1;
        font-weight: 500;
    }
    
    .summary-value {
        color: #ffffff;
        font-weight: 600;
    }
    
    .success-message {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.15) 0%, rgba(0, 242, 254, 0.15) 100%);
        border: 2px solid rgba(0, 255, 136, 0.5);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        animation: fadeInUp 0.5s ease-in-out;
    }
    
    .success-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
    }
    
    .success-title {
        font-size: 2rem;
        font-weight: 700;
        color: #00ff88;
        margin-bottom: 1rem;
    }
    
    .success-text {
        color: #b8b8d1;
        font-size: 1.1rem;
    }
    
    div[data-testid="stMultiSelect"] > div {
        background: rgba(255, 255, 255, 0.08) !important;
        border-radius: 10px !important;
    }
    
    div[data-testid="stMultiSelect"] span {
        color: #ffffff !important;
    }
    
    .stRadio > div {
        background: rgba(255, 255, 255, 0.05);
        padding: 1rem;
        border-radius: 10px;
    }
    
    .stRadio > div > label > div {
        color: #ffffff !important;
    }
    
    .stCheckbox > label > div {
        color: #ffffff !important;
    }
    
    hr {
        border-color: rgba(79, 172, 254, 0.3) !important;
        margin: 2rem 0 !important;
    }
    
    .info-badge {
        display: inline-block;
        background: rgba(79, 172, 254, 0.2);
        color: #00f2fe;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-size: 0.9rem;
        font-weight: 500;
        margin: 0.2rem;
    }
    
    @media (max-width: 768px) {
        .main-header h1 {
            font-size: 2.5rem;
        }
        
        .main-header p {
            font-size: 1rem;
        }
        
        .form-container {
            padding: 1.5rem;
        }
        
        .section-title {
            font-size: 1.3rem;
        }
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

st.markdown(f"""
<div class="main-header">
    <h1>{get_icon('rocket', size=56)} MHFADev</h1>
    <p>Profesional Website Development Services - Wujudkan Website Impian Anda</p>
</div>
""", unsafe_allow_html=True)

if 'step' not in st.session_state:
    st.session_state.step = 1
    st.session_state.form_data = {}

if st.session_state.step == 1:
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    
    st.markdown(f'<h2 class="section-title">{get_icon("clipboard")} Informasi Klien</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        nama = st.text_input("Nama Lengkap *", placeholder="Masukkan nama lengkap Anda")
        email = st.text_input("Email *", placeholder="email@example.com")
    
    with col2:
        no_hp = st.text_input("Nomor WhatsApp *", placeholder="08xxxxxxxxxx")
        perusahaan = st.text_input("Nama Perusahaan/Brand (Opsional)", placeholder="Nama perusahaan Anda")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("palette")} Detail Proyek Website</h2>', unsafe_allow_html=True)
    
    tujuan_website = st.selectbox(
        "Website Untuk Apa? *",
        ["Pilih tujuan website...", 
         "Company Profile / Portofolio", 
         "E-Commerce / Toko Online", 
         "Landing Page / Promosi",
         "Blog / Berita",
         "Aplikasi Web / Dashboard",
         "Website Pribadi",
         "Edukatif / E-Learning",
         "Komunitas / Forum",
         "Lainnya"],
        key="tujuan_website_select"
    )
    
    tujuan_custom = ""
    if tujuan_website == "Lainnya":
        tujuan_custom = st.text_input("Sebutkan tujuan website Anda", placeholder="Deskripsikan tujuan website...")
    
    if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya":
        st.info(f"💡 Pilihan form di bawah telah disesuaikan untuk {tujuan_website}")
    
    deskripsi_proyek = st.text_area(
        "Deskripsi Proyek *",
        placeholder="Jelaskan secara detail tentang website yang Anda inginkan, fitur-fitur yang dibutuhkan, dan target audience...",
        height=120
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("palette")} Tema & Desain</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    color_options = get_color_theme_options(tujuan_website) if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya" else [
        "Pilih tema warna...",
        "Dark Theme (Gelap & Modern)",
        "Light Theme (Terang & Minimalis)",
        "Colorful (Penuh Warna & Energik)",
        "Gradient (Gradasi Warna)",
        "Monochrome (Hitam Putih)",
        "Custom (Sesuai Brand Colors)"
    ]
    
    design_options = get_design_options(tujuan_website) if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya" else [
        "Pilih gaya desain...",
        "Modern & Minimalis",
        "Professional & Corporate",
        "Creative & Artistic",
        "Futuristic & Tech",
        "Elegant & Luxury",
        "Playful & Fun",
        "Classic & Vintage"
    ]
    
    layout_options = get_layout_options(tujuan_website) if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya" else [
        "Pilih layout...",
        "Single Page (One Page)",
        "Multi Page (Beberapa Halaman)",
        "Parallax Scrolling",
        "Grid Layout",
        "Card Based",
        "Full Screen Sections",
        "Custom Layout"
    ]
    
    with col1:
        tema_warna = st.selectbox(
            "Tema Warna Utama *",
            color_options
        )
        
        gaya_desain = st.selectbox(
            "Gaya Desain *",
            design_options
        )
    
    with col2:
        layout_preference = st.selectbox(
            "Layout Preference *",
            layout_options
        )
        
        referensi_website = st.text_input(
            "Referensi Website (Opsional)",
            placeholder="https://example.com"
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("sparkles")} Animasi & Interaksi</h2>', unsafe_allow_html=True)
    
    animation_options = get_animation_options(tujuan_website) if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya" else [
        "Smooth Scrolling",
        "Fade In/Out Effects",
        "Slide Animations",
        "Parallax Effects",
        "Hover Effects",
        "Loading Animations",
        "Transition Effects",
        "3D Animations",
        "Micro Interactions",
        "Tidak Perlu Animasi"
    ]
    
    animasi = st.multiselect(
        "Jenis Animasi yang Diinginkan *",
        animation_options
    )
    
    col1, col2 = st.columns(2)
    with col1:
        kecepatan_animasi = st.select_slider(
            "Kecepatan Animasi",
            options=["Lambat", "Sedang", "Cepat"],
            value="Sedang"
        )
    
    with col2:
        responsiveness = st.radio(
            "Responsiveness *",
            ["Mobile First (Fokus Mobile)", 
             "Desktop & Mobile Balance",
             "Desktop First (Fokus Desktop)"],
            index=1
        )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("zap")} Fitur & Fungsionalitas</h2>', unsafe_allow_html=True)
    
    feature_options = get_feature_options(tujuan_website) if tujuan_website != "Pilih tujuan website..." and tujuan_website != "Lainnya" else [
        "Contact Form",
        "Live Chat",
        "Google Maps Integration",
        "Social Media Integration",
        "Newsletter/Email Subscription",
        "Search Functionality",
        "User Login/Register",
        "Admin Dashboard",
        "Payment Gateway",
        "Multi Language",
        "SEO Optimization",
        "Analytics Integration",
        "Blog/CMS System",
        "Booking System",
        "Gallery/Portfolio Section"
    ]
    
    fitur_tambahan = st.multiselect(
        "Fitur yang Dibutuhkan",
        feature_options
    )
    
    col1, col2 = st.columns(2)
    with col1:
        deadline = st.selectbox(
            "Timeline/Deadline *",
            ["Pilih timeline...",
             "1-2 Minggu (Express)",
             "2-4 Minggu (Normal)",
             "1-2 Bulan (Standard)",
             "2-3 Bulan (Complex)",
             "Fleksibel"]
        )
    
    with col2:
        budget_range = st.selectbox(
            "Budget Range *",
            ["Pilih budget range...",
             "< Rp 1.000.000",
             "Rp 1.000.000 - Rp 3.000.000",
             "Rp 3.000.000 - Rp 5.000.000",
             "Rp 5.000.000 - Rp 10.000.000",
             "> Rp 10.000.000"]
        )
    
    catatan_tambahan = st.text_area(
        "Catatan/Permintaan Khusus",
        placeholder="Ada hal lain yang ingin Anda sampaikan?",
        height=80
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("paperclip")} Upload File Pendukung (Opsional)</h2>', unsafe_allow_html=True)
    st.markdown('<p style="color: #b8b8d1; margin-bottom: 1rem;">Upload referensi desain, logo, atau assets lainnya (Max 5 file, masing-masing max 10MB)</p>', unsafe_allow_html=True)
    
    uploaded_files = st.file_uploader(
        "Pilih file",
        type=['png', 'jpg', 'jpeg', 'pdf', 'doc', 'docx', 'zip'],
        accept_multiple_files=True,
        help="Format: PNG, JPG, PDF, DOC, DOCX, ZIP"
    )
    
    if uploaded_files:
        if len(uploaded_files) > 5:
            st.warning("⚠️ Maksimal 5 file. Hanya 5 file pertama yang akan diproses.")
            uploaded_files = uploaded_files[:5]
        
        st.markdown('<div style="margin-top: 1rem;">', unsafe_allow_html=True)
        for idx, file in enumerate(uploaded_files, 1):
            file_size = file.size / (1024 * 1024)
            if file_size > 10:
                st.error(f"❌ {file.name} terlalu besar ({file_size:.2f} MB). Maksimal 10MB per file.")
            else:
                st.success(f"✓ {idx}. {file.name} ({file_size:.2f} MB)")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 class="section-title">{get_icon("credit_card")} Metode Pembayaran</h2>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns(3)
    
    payment_method = st.radio(
        "Pilih Metode Pembayaran *",
        ["Cash/Transfer Bank", "DANA", "GoPay"],
        horizontal=True
    )
    
    if payment_method == "Cash/Transfer Bank":
        st.info("💰 **Cash/Transfer Bank** - Pembayaran via transfer bank atau tunai saat bertemu")
    elif payment_method == "DANA":
        st.info("📱 **DANA** - Pembayaran via aplikasi DANA dengan QR Code atau nomor")
    elif payment_method == "GoPay":
        st.info("💚 **GoPay** - Pembayaran via aplikasi GoPay dengan QR Code atau nomor")
    
    sistem_pembayaran = st.radio(
        "Sistem Pembayaran",
        ["DP 50% + Pelunasan saat selesai", 
         "Full Payment di awal",
         "Cicilan (Nego)"],
        index=0
    )
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("📝 Lanjut ke Preview Pesanan", type="primary"):
        if not nama or not email or not no_hp:
            st.error("❌ Mohon lengkapi informasi klien (Nama, Email, No HP)")
        elif tujuan_website == "Pilih tujuan website...":
            st.error("❌ Mohon pilih tujuan website")
        elif not deskripsi_proyek:
            st.error("❌ Mohon isi deskripsi proyek")
        elif tema_warna == "Pilih tema warna...":
            st.error("❌ Mohon pilih tema warna")
        elif gaya_desain == "Pilih gaya desain...":
            st.error("❌ Mohon pilih gaya desain")
        elif layout_preference == "Pilih layout...":
            st.error("❌ Mohon pilih layout preference")
        elif not animasi:
            st.error("❌ Mohon pilih minimal 1 jenis animasi")
        elif deadline == "Pilih timeline...":
            st.error("❌ Mohon pilih timeline/deadline")
        elif budget_range == "Pilih budget range...":
            st.error("❌ Mohon pilih budget range")
        else:
            file_size_error = False
            if uploaded_files:
                for file in uploaded_files[:5]:
                    if file.size / (1024 * 1024) > 10:
                        file_size_error = True
                        break
            
            if file_size_error:
                st.error("❌ Ada file yang melebihi batas 10MB. Mohon hapus atau ganti file tersebut.")
            else:
                st.session_state.form_data = {
                    "nama": nama,
                    "email": email,
                    "no_hp": no_hp,
                    "perusahaan": perusahaan,
                    "tujuan_website": tujuan_website if tujuan_website != "Lainnya" else tujuan_custom,
                    "deskripsi_proyek": deskripsi_proyek,
                    "tema_warna": tema_warna,
                    "gaya_desain": gaya_desain,
                    "layout_preference": layout_preference,
                    "referensi_website": referensi_website,
                    "animasi": ", ".join(animasi),
                    "kecepatan_animasi": kecepatan_animasi,
                    "responsiveness": responsiveness,
                    "fitur_tambahan": ", ".join(fitur_tambahan) if fitur_tambahan else "Tidak ada",
                    "deadline": deadline,
                    "budget_range": budget_range,
                    "catatan_tambahan": catatan_tambahan,
                    "payment_method": payment_method,
                    "sistem_pembayaran": sistem_pembayaran,
                    "tanggal_order": datetime.now().strftime("%d %B %Y, %H:%M WIB")
                }
                st.session_state.uploaded_files = uploaded_files[:5] if uploaded_files else []
                st.session_state.step = 2
                st.rerun()

elif st.session_state.step == 2:
    data = st.session_state.form_data
    
    st.markdown('<div class="summary-box">', unsafe_allow_html=True)
    st.markdown('<h2 class="summary-title">📋 Preview Pesanan Anda</h2>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 👤 Informasi Klien")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Nama:</span><span class="summary-value">{data["nama"]}</span></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="summary-item"><span class="summary-label">Email:</span><span class="summary-value">{data["email"]}</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="summary-item"><span class="summary-label">No WhatsApp:</span><span class="summary-value">{data["no_hp"]}</span></div>', unsafe_allow_html=True)
        if data["perusahaan"]:
            st.markdown(f'<div class="summary-item"><span class="summary-label">Perusahaan:</span><span class="summary-value">{data["perusahaan"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🎯 Detail Proyek")
    st.markdown(f'<div class="summary-item"><span class="summary-label">Tujuan Website:</span><span class="summary-value">{data["tujuan_website"]}</span></div>', unsafe_allow_html=True)
    st.markdown(f'<div class="summary-item"><span class="summary-label">Deskripsi:</span><span class="summary-value">{data["deskripsi_proyek"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 🎨 Tema & Desain")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Tema Warna:</span><span class="summary-value">{data["tema_warna"]}</span></div>', unsafe_allow_html=True)
        st.markdown(f'<div class="summary-item"><span class="summary-label">Gaya Desain:</span><span class="summary-value">{data["gaya_desain"]}</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Layout:</span><span class="summary-value">{data["layout_preference"]}</span></div>', unsafe_allow_html=True)
        if data["referensi_website"]:
            st.markdown(f'<div class="summary-item"><span class="summary-label">Referensi:</span><span class="summary-value">{data["referensi_website"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### ✨ Animasi & Interaksi")
    st.markdown(f'<div class="summary-item"><span class="summary-label">Animasi:</span><span class="summary-value">{data["animasi"]}</span></div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Kecepatan:</span><span class="summary-value">{data["kecepatan_animasi"]}</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Responsiveness:</span><span class="summary-value">{data["responsiveness"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### ⚡ Fitur & Timeline")
    st.markdown(f'<div class="summary-item"><span class="summary-label">Fitur Tambahan:</span><span class="summary-value">{data["fitur_tambahan"]}</span></div>', unsafe_allow_html=True)
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Timeline:</span><span class="summary-value">{data["deadline"]}</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Budget Range:</span><span class="summary-value">{data["budget_range"]}</span></div>', unsafe_allow_html=True)
    
    if data["catatan_tambahan"]:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Catatan:</span><span class="summary-value">{data["catatan_tambahan"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("### 💳 Pembayaran")
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Metode:</span><span class="summary-value">{data["payment_method"]}</span></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="summary-item"><span class="summary-label">Sistem:</span><span class="summary-value">{data["sistem_pembayaran"]}</span></div>', unsafe_allow_html=True)
    
    st.markdown(f'<div class="summary-item"><span class="summary-label">Tanggal Order:</span><span class="summary-value">{data["tanggal_order"]}</span></div>', unsafe_allow_html=True)
    
    uploaded_files_session = st.session_state.get('uploaded_files', [])
    if uploaded_files_session:
        st.markdown("---")
        st.markdown("### 📎 File Pendukung")
        for idx, file in enumerate(uploaded_files_session, 1):
            file_size = file.size / (1024 * 1024)
            st.markdown(f'<div class="summary-item"><span class="summary-label">{idx}. {file.name}</span><span class="summary-value">{file_size:.2f} MB</span></div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2 = st.columns([1, 1])
    with col1:
        if st.button("⬅️ Kembali & Edit", use_container_width=True):
            st.session_state.step = 1
            st.rerun()
    
    with col2:
        if st.button("✅ Konfirmasi & Kirim Pesanan", type="primary", use_container_width=True):
            try:
                result = insert_order(data)
                order_id = result['id']
                order_number = result['order_number']
                
                uploaded_files_session = st.session_state.get('uploaded_files', [])
                if uploaded_files_session:
                    os.makedirs('uploads', exist_ok=True)
                    saved_files = []
                    for file in uploaded_files_session:
                        safe_filename = f"{order_number}_{file.name}"
                        file_path = os.path.join('uploads', safe_filename)
                        with open(file_path, 'wb') as f:
                            f.write(file.getbuffer())
                        saved_files.append(safe_filename)
                    
                    update_uploaded_files(order_id, ', '.join(saved_files))
                
                send_order_confirmation_email(data, order_number)
                send_admin_notification(data, order_number)
                
                send_discord_order_notification(data, order_number)
                mark_discord_notified(order_id)
                
                st.session_state.order_result = result
                st.session_state.step = 3
                st.rerun()
            except Exception as e:
                st.error(f"❌ Terjadi kesalahan saat menyimpan pesanan: {str(e)}")
                st.error("Silakan coba lagi atau hubungi admin jika masalah berlanjut.")

elif st.session_state.step == 3:
    data = st.session_state.form_data
    order_info = st.session_state.get('order_result', {})
    
    st.markdown('<div class="success-message">', unsafe_allow_html=True)
    st.markdown(f'<div class="success-icon">{get_icon("check_circle", color="#00ff88", size=64)}</div>', unsafe_allow_html=True)
    st.markdown('<h1 class="success-title">Pesanan Berhasil Dikirim!</h1>', unsafe_allow_html=True)
    if order_info.get('order_number'):
        st.markdown(f'<p class="success-text" style="font-size: 1.3rem; margin: 1rem 0;">Nomor Pesanan: <strong style="color: #00f2fe;">{order_info["order_number"]}</strong></p>', unsafe_allow_html=True)
    st.markdown(f'<p class="success-text">Terima kasih <strong>{data["nama"]}</strong> telah mempercayai MHFADev untuk membuat website Anda!</p>', unsafe_allow_html=True)
    st.markdown('<p class="success-text">Tim kami akan segera menghubungi Anda melalui WhatsApp dalam 1x24 jam untuk diskusi lebih lanjut.</p>', unsafe_allow_html=True)
    st.markdown('<p class="success-text" style="margin-top: 1.5rem;">Simpan nomor pesanan Anda untuk proses pembayaran di halaman <strong>Payment Page</strong>.</p>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("### 📱 Langkah Selanjutnya")
    st.markdown("""
    <div style="color: #b8b8d1; line-height: 1.8;">
        <p>✓ <strong>Konfirmasi</strong> - Anda akan dihubungi via WhatsApp untuk konfirmasi detail</p>
        <p>✓ <strong>Konsultasi</strong> - Diskusi lebih detail tentang proyek dan estimasi harga</p>
        <p>✓ <strong>Pembayaran</strong> - Pembayaran sesuai sistem yang dipilih</p>
        <p>✓ <strong>Pengerjaan</strong> - Tim kami mulai mengerjakan website Anda</p>
        <p>✓ <strong>Review & Revisi</strong> - Anda dapat memberikan feedback dan permintaan revisi</p>
        <p>✓ <strong>Delivery</strong> - Website selesai dan siap diluncurkan!</p>
    </div>
    """, unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown("### 📞 Kontak Kami")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("**📧 Email**")
        st.markdown("contact@mhfadev.com")
    with col2:
        st.markdown("**💬 WhatsApp**")
        st.markdown("+62 812-3456-7890")
    with col3:
        st.markdown("**🌐 Website**")
        st.markdown("www.mhfadev.com")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔄 Buat Pesanan Baru", type="primary", use_container_width=True):
        st.session_state.step = 1
        st.session_state.form_data = {}
        st.rerun()

st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown(f"""
<div style="text-align: center; color: #b8b8d1; padding: 2rem 0; border-top: 1px solid rgba(79, 172, 254, 0.2);">
    <p style="margin: 0;">© 2025 MHFADev - Professional Website Development Services</p>
    <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">Crafted with {get_icon("heart", color="#ff6b6b", size=16)} for Your Digital Success</p>
</div>
""", unsafe_allow_html=True)
