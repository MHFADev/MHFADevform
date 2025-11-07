import streamlit as st
from datetime import datetime
import random
import string

st.set_page_config(
    page_title="Payment Gateway - MHFADev",
    page_icon="💳",
    layout="wide"
)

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
    
    .payment-header {
        text-align: center;
        padding: 2rem 0;
        margin-bottom: 2rem;
    }
    
    .payment-header h1 {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(120deg, #00f2fe 0%, #4facfe 50%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    
    .payment-header p {
        font-size: 1.1rem;
        color: #b8b8d1;
        font-weight: 300;
    }
    
    .payment-method-card {
        background: rgba(255, 255, 255, 0.05);
        border: 2px solid rgba(79, 172, 254, 0.3);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        margin: 10px 0;
        height: 100%;
    }
    
    .payment-method-card:hover {
        transform: translateY(-5px);
        border-color: #00f2fe;
        box-shadow: 0 5px 20px rgba(79, 172, 254, 0.4);
        background: rgba(255, 255, 255, 0.08);
    }
    
    .payment-icon {
        font-size: 4rem;
        margin-bottom: 1rem;
    }
    
    .payment-name {
        color: #ffffff;
        font-weight: 600;
        font-size: 1.3rem;
        margin-bottom: 0.5rem;
    }
    
    .payment-desc {
        color: #b8b8d1;
        font-size: 0.9rem;
    }
    
    .info-box {
        background: rgba(79, 172, 254, 0.1);
        border: 1px solid rgba(79, 172, 254, 0.3);
        border-radius: 10px;
        padding: 1rem;
        margin: 1rem 0;
        color: #b8b8d1;
    }
    
    .qr-container {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 1.5rem 0;
    }
    
    .payment-details {
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .detail-row {
        display: flex;
        justify-content: space-between;
        padding: 0.8rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        color: #b8b8d1;
    }
    
    .detail-label {
        font-weight: 500;
    }
    
    .detail-value {
        color: #ffffff;
        font-weight: 600;
    }
    
    .stButton > button {
        background: linear-gradient(120deg, #4facfe 0%, #00f2fe 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 0.75rem 2rem !important;
        font-size: 1.1rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
        width: 100% !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(79, 172, 254, 0.4) !important;
    }
    
    .success-box {
        background: linear-gradient(135deg, rgba(0, 255, 136, 0.15) 0%, rgba(0, 242, 254, 0.15) 100%);
        border: 2px solid rgba(0, 255, 136, 0.5);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        margin: 2rem 0;
    }
    
    .success-icon {
        font-size: 5rem;
        margin-bottom: 1rem;
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

st.markdown('<div class="payment-header"><h1>💳 Payment Gateway</h1><p>Simulasi Pembayaran DANA & GoPay - MHFADev</p></div>', unsafe_allow_html=True)

st.markdown('<div class="info-box">ℹ️ <strong>Info:</strong> Ini adalah simulasi payment gateway untuk development. Dalam production, ini akan terintegrasi dengan API DANA dan GoPay yang sebenarnya.</div>', unsafe_allow_html=True)

if 'payment_step' not in st.session_state:
    st.session_state.payment_step = 1
    st.session_state.payment_data = {}

if st.session_state.payment_step == 1:
    st.markdown("### 📋 Informasi Pembayaran")
    
    col1, col2 = st.columns(2)
    with col1:
        order_number = st.text_input("Nomor Pesanan", placeholder="MHF-20250107-1234")
        amount = st.number_input("Jumlah Pembayaran (Rp)", min_value=100000, max_value=100000000, value=3000000, step=100000)
    
    with col2:
        customer_name = st.text_input("Nama Pelanggan", placeholder="John Doe")
        customer_phone = st.text_input("Nomor HP", placeholder="08xxxxxxxxxx")
    
    st.markdown("### 💳 Pilih Metode Pembayaran")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div class="payment-method-card">
            <div class="payment-icon">💵</div>
            <div class="payment-name">Cash/Transfer</div>
            <div class="payment-desc">Transfer Bank Manual</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Pilih Cash/Transfer", key="btn_cash", use_container_width=True):
            if order_number and customer_name and customer_phone:
                st.session_state.payment_data = {
                    'method': 'Cash/Transfer',
                    'order_number': order_number,
                    'amount': amount,
                    'customer_name': customer_name,
                    'customer_phone': customer_phone,
                    'transaction_id': f"TRX-{''.join(random.choices(string.ascii_uppercase + string.digits, k=12))}"
                }
                st.session_state.payment_step = 2
                st.rerun()
            else:
                st.error("Mohon lengkapi semua field!")
    
    with col2:
        st.markdown("""
        <div class="payment-method-card">
            <div class="payment-icon">📱</div>
            <div class="payment-name">DANA</div>
            <div class="payment-desc">Pembayaran via DANA</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Pilih DANA", key="btn_dana", use_container_width=True):
            if order_number and customer_name and customer_phone:
                st.session_state.payment_data = {
                    'method': 'DANA',
                    'order_number': order_number,
                    'amount': amount,
                    'customer_name': customer_name,
                    'customer_phone': customer_phone,
                    'transaction_id': f"DANA-{''.join(random.choices(string.digits, k=16))}"
                }
                st.session_state.payment_step = 2
                st.rerun()
            else:
                st.error("Mohon lengkapi semua field!")
    
    with col3:
        st.markdown("""
        <div class="payment-method-card">
            <div class="payment-icon">💚</div>
            <div class="payment-name">GoPay</div>
            <div class="payment-desc">Pembayaran via GoPay</div>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Pilih GoPay", key="btn_gopay", use_container_width=True):
            if order_number and customer_name and customer_phone:
                st.session_state.payment_data = {
                    'method': 'GoPay',
                    'order_number': order_number,
                    'amount': amount,
                    'customer_name': customer_name,
                    'customer_phone': customer_phone,
                    'transaction_id': f"GOPAY-{''.join(random.choices(string.digits, k=16))}"
                }
                st.session_state.payment_step = 2
                st.rerun()
            else:
                st.error("Mohon lengkapi semua field!")

elif st.session_state.payment_step == 2:
    data = st.session_state.payment_data
    
    st.markdown("### 📄 Detail Pembayaran")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
        <div class="payment-details">
            <div class="detail-row">
                <span class="detail-label">Metode Pembayaran</span>
                <span class="detail-value">{data['method']}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Nomor Pesanan</span>
                <span class="detail-value">{data['order_number']}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Nama Pelanggan</span>
                <span class="detail-value">{data['customer_name']}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Nomor HP</span>
                <span class="detail-value">{data['customer_phone']}</span>
            </div>
            <div class="detail-row">
                <span class="detail-label">Transaction ID</span>
                <span class="detail-value">{data['transaction_id']}</span>
            </div>
            <div class="detail-row" style="border-bottom: none; font-size: 1.2rem; margin-top: 1rem;">
                <span class="detail-label" style="color: #00f2fe;">Total Pembayaran</span>
                <span class="detail-value" style="color: #00f2fe; font-size: 1.5rem;">Rp {data['amount']:,}</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        if data['method'] in ['DANA', 'GoPay']:
            st.markdown("### 📱 Scan QR Code")
            st.markdown("""
            <div class="qr-container">
                <div style="font-size: 8rem; margin: 2rem 0;">📲</div>
                <h3 style="color: #333; margin-bottom: 1rem;">Scan dengan aplikasi """ + data['method'] + """</h3>
                <p style="color: #666;">QR Code untuk pembayaran Rp """ + f"{data['amount']:,}" + """</p>
            </div>
            """, unsafe_allow_html=True)
            
            st.info(f"💡 Buka aplikasi {data['method']} dan scan QR code di atas untuk melanjutkan pembayaran")
        else:
            st.markdown("### 🏦 Informasi Transfer Bank")
            st.markdown("""
            <div class="payment-details">
                <div class="detail-row">
                    <span class="detail-label">Nama Bank</span>
                    <span class="detail-value">Bank BCA</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Nomor Rekening</span>
                    <span class="detail-value">1234567890</span>
                </div>
                <div class="detail-row">
                    <span class="detail-label">Atas Nama</span>
                    <span class="detail-value">PT. MHFADev Solutions</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            st.warning("⚠️ Silakan transfer sesuai nominal yang tertera dan konfirmasi pembayaran Anda")
    
    with col2:
        st.markdown("### ⏱️ Status")
        st.markdown(f"""
        <div class="payment-details">
            <div style="text-align: center; padding: 2rem 0;">
                <div style="font-size: 3rem; margin-bottom: 1rem;">⏳</div>
                <div style="color: #ffc107; font-weight: 600; font-size: 1.1rem;">Menunggu Pembayaran</div>
                <div style="color: #b8b8d1; margin-top: 0.5rem; font-size: 0.9rem;">Berlaku sampai<br>{(datetime.now().replace(hour=23, minute=59)).strftime('%d %B %Y, %H:%M')}</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Kembali", use_container_width=True):
            st.session_state.payment_step = 1
            st.rerun()
    
    with col2:
        if st.button("✅ Simulasi Pembayaran Berhasil", type="primary", use_container_width=True):
            st.session_state.payment_step = 3
            st.rerun()
    
    with col3:
        if st.button("❌ Batalkan", use_container_width=True):
            st.session_state.payment_step = 1
            st.session_state.payment_data = {}
            st.rerun()

elif st.session_state.payment_step == 3:
    data = st.session_state.payment_data
    
    st.markdown("""
    <div class="success-box">
        <div class="success-icon">✅</div>
        <h1 style="color: #00ff88; font-size: 2.5rem; margin-bottom: 1rem;">Pembayaran Berhasil!</h1>
        <p style="color: #b8b8d1; font-size: 1.1rem;">Transaksi Anda telah diproses dengan sukses</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📋 Detail Transaksi")
    st.markdown(f"""
    <div class="payment-details">
        <div class="detail-row">
            <span class="detail-label">Transaction ID</span>
            <span class="detail-value">{data['transaction_id']}</span>
        </div>
        <div class="detail-row">
            <span class="detail-label">Metode Pembayaran</span>
            <span class="detail-value">{data['method']}</span>
        </div>
        <div class="detail-row">
            <span class="detail-label">Nomor Pesanan</span>
            <span class="detail-value">{data['order_number']}</span>
        </div>
        <div class="detail-row">
            <span class="detail-label">Jumlah Dibayar</span>
            <span class="detail-value">Rp {data['amount']:,}</span>
        </div>
        <div class="detail-row">
            <span class="detail-label">Waktu Transaksi</span>
            <span class="detail-value">{datetime.now().strftime('%d %B %Y, %H:%M:%S WIB')}</span>
        </div>
        <div class="detail-row" style="border-bottom: none;">
            <span class="detail-label">Status</span>
            <span class="detail-value" style="color: #00ff88;">✓ Berhasil</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.success("🎉 Terima kasih! Anda akan menerima email konfirmasi pembayaran segera.")
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    if st.button("🔄 Transaksi Baru", type="primary", use_container_width=True):
        st.session_state.payment_step = 1
        st.session_state.payment_data = {}
        st.rerun()

st.markdown("""
<br><br>
<div style="text-align: center; color: #b8b8d1; padding: 2rem 0; border-top: 1px solid rgba(79, 172, 254, 0.2);">
    <p style="margin: 0;">© 2025 MHFADev - Professional Website Development Services</p>
    <p style="margin: 0.5rem 0 0 0; font-size: 0.9rem;">Payment Gateway Simulation</p>
</div>
""", unsafe_allow_html=True)
