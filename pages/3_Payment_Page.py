import streamlit as st
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import get_order_by_number, update_payment_info, mark_discord_notified
from payment_service import generate_gopay_qr, generate_dana_qr, save_payment_proof, get_payment_info
from discord_service import send_discord_order_notification, send_discord_payment_confirmation

st.set_page_config(
    page_title="Payment - MHFADev",
    page_icon="💳",
    layout="wide"
)

svg_icons = {
    'check_circle': '<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>',
    'qr_code': '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>',
    'upload': '<svg xmlns="http://www.w3.org/2000/svg" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>',
    'phone': '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="2" width="14" height="20" rx="2" ry="2"></rect><line x1="12" y1="18" x2="12.01" y2="18"></line></svg>',
    'credit_card': '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="1" y="4" width="22" height="16" rx="2" ry="2"></rect><line x1="1" y1="10" x2="23" y2="10"></line></svg>',
    'clock': '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>',
}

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
    
    .payment-container {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 20px;
        padding: 2.5rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        margin-bottom: 2rem;
    }
    
    .pay-button-container {
        text-align: center;
        margin: 2rem 0;
    }
    
    .pay-button {
        display: inline-block;
        background: linear-gradient(135deg, #00f2fe 0%, #4facfe 100%);
        color: white;
        padding: 1.2rem 3rem;
        border-radius: 50px;
        font-size: 1.3rem;
        font-weight: 700;
        text-decoration: none;
        box-shadow: 0 10px 30px rgba(79, 172, 254, 0.4);
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
        text-align: center;
        min-width: 250px;
    }
    
    .pay-button:hover {
        transform: translateY(-5px);
        box-shadow: 0 15px 40px rgba(79, 172, 254, 0.6);
    }
    
    .pay-button-gopay {
        background: linear-gradient(135deg, #00AA13 0%, #00D41F 100%);
    }
    
    .pay-button-dana {
        background: linear-gradient(135deg, #118EEA 0%, #2BA4F5 100%);
    }
    
    .qr-divider {
        display: flex;
        align-items: center;
        margin: 2rem 0;
        color: #b8b8d1;
    }
    
    .qr-divider::before,
    .qr-divider::after {
        content: '';
        flex: 1;
        border-bottom: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .qr-divider span {
        padding: 0 1rem;
        font-size: 0.9rem;
    }
    
    .qr-container {
        background: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin: 1.5rem 0;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.1);
    }
    
    .qr-container img {
        max-width: 300px;
        margin: 1rem auto;
    }
    
    .qr-container h3 {
        color: #333;
        margin-bottom: 0.5rem;
    }
    
    .qr-container p {
        color: #666;
        font-size: 0.95rem;
    }
    
    .payment-info {
        background: rgba(79, 172, 254, 0.1);
        border: 1px solid rgba(79, 172, 254, 0.3);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
        color: #b8b8d1;
    }
    
    .payment-info-item {
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 0.8rem 0;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .payment-info-item:last-child {
        border-bottom: none;
    }
    
    .payment-info-label {
        font-weight: 500;
        color: #b8b8d1;
        flex: 1;
    }
    
    .payment-info-value {
        color: #ffffff;
        font-weight: 600;
        text-align: right;
    }
    
    .success-modal {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 9999;
        animation: fadeIn 0.3s ease-in-out;
    }
    
    .success-content {
        background: linear-gradient(135deg, rgba(15, 12, 41, 0.95) 0%, rgba(48, 43, 99, 0.95) 100%);
        border: 2px solid rgba(0, 255, 136, 0.5);
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        max-width: 500px;
        animation: slideUp 0.5s ease-out;
    }
    
    .success-icon {
        color: #00ff88;
        margin-bottom: 1.5rem;
        animation: scaleIn 0.5s ease-out 0.2s both;
    }
    
    .success-title {
        font-size: 2rem;
        font-weight: 700;
        color: #00ff88;
        margin-bottom: 1rem;
        animation: fadeInUp 0.5s ease-out 0.3s both;
    }
    
    .success-message {
        color: #b8b8d1;
        font-size: 1.1rem;
        line-height: 1.6;
        animation: fadeInUp 0.5s ease-out 0.4s both;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    @keyframes slideUp {
        from {
            opacity: 0;
            transform: translateY(30px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes scaleIn {
        from {
            opacity: 0;
            transform: scale(0.5);
        }
        to {
            opacity: 1;
            transform: scale(1);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.08) !important;
        border: 1px solid rgba(79, 172, 254, 0.3) !important;
        border-radius: 10px !important;
        color: #ffffff !important;
        padding: 12px !important;
    }
    
    .stTextInput label {
        color: #b8b8d1 !important;
        font-weight: 500 !important;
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
    
    .icon-inline {
        display: inline-block;
        vertical-align: middle;
        margin-right: 8px;
    }
    
    @media (max-width: 768px) {
        .payment-header h1 {
            font-size: 1.8rem;
        }
        
        .payment-header p {
            font-size: 0.9rem;
        }
        
        .payment-container {
            padding: 1.2rem;
            margin-bottom: 1rem;
        }
        
        .pay-button {
            width: 100%;
            font-size: 1rem;
            padding: 1rem 1.5rem;
            min-width: auto;
        }
        
        .qr-container {
            padding: 1.5rem;
        }
        
        .qr-container img {
            max-width: 200px;
        }
        
        .qr-container h3 {
            font-size: 1.1rem;
        }
        
        .payment-info-item {
            flex-direction: column;
            align-items: flex-start;
            gap: 0.3rem;
        }
        
        .payment-info-value {
            text-align: left;
        }
        
        .success-content {
            padding: 2rem 1.5rem;
            margin: 0 1rem;
        }
        
        .success-title {
            font-size: 1.5rem;
        }
        
        .success-message {
            font-size: 0.95rem;
        }
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

st.markdown(f'<div class="payment-header"><h1>{svg_icons["credit_card"]} Payment Gateway</h1><p>Selesaikan Pembayaran Anda</p></div>', unsafe_allow_html=True)

query_params = st.query_params
order_number_param = query_params.get('order_number', None)

if 'payment_step' not in st.session_state:
    st.session_state.payment_step = 'order_lookup'

if order_number_param and 'auto_loaded' not in st.session_state:
    order = get_order_by_number(order_number_param)
    if order:
        st.session_state.current_order = order
        st.session_state.payment_step = 'payment_detail'
        st.session_state.auto_loaded = True
        st.rerun()

if st.session_state.payment_step == 'order_lookup':
    st.markdown('<div class="payment-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 style="color: #00f2fe; margin-bottom: 1.5rem;">{svg_icons["qr_code"]} Cari Pesanan Anda</h2>', unsafe_allow_html=True)
    
    order_number_input = st.text_input(
        "Masukkan Nomor Order",
        placeholder="MHF-20250107-1234",
        help="Nomor order yang Anda terima saat melakukan pemesanan"
    )
    
    if st.button("Cari Pesanan", type="primary"):
        if order_number_input:
            order = get_order_by_number(order_number_input)
            if order:
                st.session_state.current_order = order
                st.session_state.payment_step = 'payment_detail'
                st.rerun()
            else:
                st.error("Order tidak ditemukan. Periksa kembali nomor order Anda.")
        else:
            st.warning("Mohon masukkan nomor order.")
    
    st.markdown('</div>', unsafe_allow_html=True)

elif st.session_state.payment_step == 'payment_detail':
    order = st.session_state.current_order
    
    st.markdown('<div class="payment-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 style="color: #00f2fe; margin-bottom: 1rem;">Detail Pesanan</h2>', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f'<div class="payment-info">', unsafe_allow_html=True)
        st.markdown(f'''
        <div class="payment-info-item">
            <span class="payment-info-label">Nomor Order</span>
            <span class="payment-info-value">{order['order_number']}</span>
        </div>
        <div class="payment-info-item">
            <span class="payment-info-label">Nama</span>
            <span class="payment-info-value">{order['nama']}</span>
        </div>
        <div class="payment-info-item">
            <span class="payment-info-label">Metode Pembayaran</span>
            <span class="payment-info-value">{order['payment_method']}</span>
        </div>
        <div class="payment-info-item">
            <span class="payment-info-label">Status</span>
            <span class="payment-info-value">{order['status']}</span>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown(f'<div class="payment-info" style="text-align: center;">', unsafe_allow_html=True)
        st.markdown(f'''
        <div style="padding: 1rem;">
            <div style="font-size: 0.9rem; color: #b8b8d1; margin-bottom: 0.5rem;">Total Pembayaran</div>
            <div style="font-size: 2rem; font-weight: 700; color: #00f2fe;">Estimasi Harga</div>
            <div style="font-size: 1rem; color: #b8b8d1; margin-top: 0.5rem;">{order['budget_range']}</div>
        </div>
        ''', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    if order['payment_method'] in ['GoPay', 'DANA']:
        st.markdown('<div class="payment-container">', unsafe_allow_html=True)
        st.markdown(f'<h2 style="color: #00f2fe; margin-bottom: 1rem;">{svg_icons["credit_card"]} Pembayaran {order["payment_method"]}</h2>', unsafe_allow_html=True)
        
        payment_info = get_payment_info(order['payment_method'])
        phone_number = payment_info.get('phone', '081234567890')
        
        amount_input = st.number_input(
            "Masukkan Jumlah yang Akan Dibayar (Rp)",
            min_value=100000,
            max_value=100000000,
            value=3000000,
            step=100000,
            help="Masukkan jumlah sesuai kesepakatan dengan admin"
        )
        
        col_gen1, col_gen2 = st.columns([1, 1])
        with col_gen1:
            if st.button("🎯 Siapkan Pembayaran", type="primary", use_container_width=True):
                if order['payment_method'] == 'GoPay':
                    qr_data = generate_gopay_qr(phone_number, amount_input, order['order_number'])
                else:
                    qr_data = generate_dana_qr(phone_number, amount_input, order['order_number'])
                
                st.session_state.qr_data = qr_data
                st.session_state.payment_amount = amount_input
                st.rerun()
        
        if 'qr_data' in st.session_state:
            qr_data = st.session_state.qr_data
            deeplink_url = qr_data.get('deeplink_url', '')
            
            button_class = "pay-button-gopay" if order['payment_method'] == 'GoPay' else "pay-button-dana"
            button_text = f"💳 Bayar dengan {order['payment_method']}"
            
            st.markdown(f'''
            <div class="pay-button-container">
                <a href="{deeplink_url}" class="pay-button {button_class}" id="payButton" target="_blank">
                    {button_text}
                </a>
                <p style="color: #b8b8d1; margin-top: 1rem; font-size: 0.9rem;">
                    Klik tombol di atas untuk membuka aplikasi {order['payment_method']}
                </p>
            </div>
            
            <div class="qr-divider">
                <span>Atau scan QR Code</span>
            </div>
            
            <div class="qr-container">
                <h3>{svg_icons["qr_code"]} Scan QR Code</h3>
                <img src="data:image/png;base64,{qr_data['qr_base64']}" alt="QR Code" style="max-width: 300px;">
                <p>{qr_data['display_text']}</p>
                <p style="margin-top: 1.5rem; font-weight: 700; font-size: 1.1rem; color: #00f2fe;">Silahkan Transfer Kesini : {qr_data['phone_number']}</p>
            </div>
            
            <script>
                // Device detection and deep linking
                const payButton = document.getElementById('payButton');
                const isMobile = /iPhone|iPad|iPod|Android/i.test(navigator.userAgent);
                
                if (payButton && isMobile) {{
                    payButton.addEventListener('click', function(e) {{
                        e.preventDefault();
                        const deeplink = this.getAttribute('href');
                        
                        // Try to open the deep link
                        window.location.href = deeplink;
                        
                        // Fallback to app store if app is not installed (after 2 seconds)
                        setTimeout(function() {{
                            const appStoreUrl = '{order["payment_method"]}' === 'GoPay' 
                                ? 'https://play.google.com/store/apps/details?id=com.gojek.app'
                                : 'https://play.google.com/store/apps/details?id=id.dana';
                            
                            if (!document.hidden) {{
                                // App not installed, redirect to store
                                // This is optional behavior
                            }}
                        }}, 2000);
                    }});
                }}
            </script>
            ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    elif order['payment_method'] == 'Cash/Transfer Bank':
        st.markdown('<div class="payment-container">', unsafe_allow_html=True)
        st.markdown(f'<h2 style="color: #00f2fe; margin-bottom: 1rem;">Informasi Transfer Bank</h2>', unsafe_allow_html=True)
        
        payment_info = get_payment_info(order['payment_method'])
        
        bank_account = payment_info.get('account_number', '1234567890')
        st.markdown(f'''
        <div class="payment-info">
            <div class="payment-info-item">
                <span class="payment-info-label">Nama Bank</span>
                <span class="payment-info-value">{payment_info.get('bank', 'BCA')}</span>
            </div>
            <div class="payment-info-item">
                <span class="payment-info-label">Atas Nama</span>
                <span class="payment-info-value">{payment_info.get('account_name', 'PT. MHFADev Solutions')}</span>
            </div>
            <div class="payment-info-item" style="margin-top: 1.5rem;">
                <span class="payment-info-label" style="font-size: 1.1rem; font-weight: 700; color: #00f2fe;">Silahkan Transfer Kesini : {bank_account}</span>
            </div>
        </div>
        <div class="payment-info" style="margin-top: 1rem; background: rgba(255, 193, 7, 0.1); border-color: rgba(255, 193, 7, 0.3);">
            <p style="margin: 0; color: #ffc107;">Transfer sesuai nominal yang telah disepakati dengan admin, lalu upload bukti transfer di bawah.</p>
        </div>
        ''', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="payment-container">', unsafe_allow_html=True)
    st.markdown(f'<h2 style="color: #00f2fe; margin-bottom: 1rem;">{svg_icons["upload"]} Upload Bukti Transfer</h2>', unsafe_allow_html=True)
    
    payment_phone = st.text_input(
        "Nomor HP Pengirim",
        placeholder="08xxxxxxxxxx",
        help="Nomor HP yang digunakan untuk transfer"
    )
    
    payment_amount = st.number_input(
        "Jumlah yang Ditransfer (Rp)",
        min_value=100000,
        max_value=100000000,
        value=3000000,
        step=100000
    )
    
    proof_file = st.file_uploader(
        "Upload Bukti Transfer",
        type=['png', 'jpg', 'jpeg', 'pdf'],
        help="Upload screenshot atau foto bukti transfer Anda"
    )
    
    if proof_file and payment_phone and payment_amount:
        if st.button("Submit Pembayaran", type="primary"):
            try:
                proof_path = save_payment_proof(proof_file, order['order_number'])
                
                update_payment_info(
                    order['id'],
                    proof_path,
                    payment_phone,
                    payment_amount
                )
                
                send_discord_order_notification(order, order['order_number'], proof_path)
                mark_discord_notified(order['id'])
                
                st.session_state.payment_step = 'success'
                st.rerun()
                
            except Exception as e:
                st.error(f"Terjadi kesalahan: {str(e)}")
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    if st.button("Kembali ke Pencarian"):
        st.session_state.payment_step = 'order_lookup'
        if 'qr_data' in st.session_state:
            del st.session_state.qr_data
        if 'auto_loaded' in st.session_state:
            del st.session_state.auto_loaded
        st.rerun()

elif st.session_state.payment_step == 'success':
    st.markdown(f'''
    <div class="success-modal">
        <div class="success-content">
            <div class="success-icon">
                {svg_icons["check_circle"]}
            </div>
            <h1 class="success-title">Orderan Anda Berhasil!</h1>
            <p class="success-message">
                Terima kasih telah melakukan pembayaran.<br>
                Bukti transfer Anda telah kami terima dan sedang diproses.<br><br>
                Tim kami akan segera menghubungi Anda untuk konfirmasi selanjutnya.
            </p>
        </div>
    </div>
    ''', unsafe_allow_html=True)
    
    if st.button("Kembali ke Beranda", type="primary"):
        st.session_state.payment_step = 'order_lookup'
        if 'current_order' in st.session_state:
            del st.session_state.current_order
        if 'qr_data' in st.session_state:
            del st.session_state.qr_data
        if 'auto_loaded' in st.session_state:
            del st.session_state.auto_loaded
        st.rerun()
