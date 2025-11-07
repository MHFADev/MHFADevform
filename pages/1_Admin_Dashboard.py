import streamlit as st
from datetime import datetime
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database import get_all_orders, update_order_status, get_order_by_id

st.set_page_config(
    page_title="Admin Dashboard - MHFADev",
    page_icon="🔐",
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
    
    .admin-header {
        text-align: center;
        padding: 2rem 0;
        margin-bottom: 2rem;
    }
    
    .admin-header h1 {
        font-size: 3rem;
        font-weight: 700;
        background: linear-gradient(120deg, #00f2fe 0%, #4facfe 50%, #00f2fe 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.5rem;
    }
    
    .admin-header p {
        font-size: 1.1rem;
        color: #b8b8d1;
        font-weight: 300;
    }
    
    .stats-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 1.5rem;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        text-align: center;
        transition: all 0.3s ease;
    }
    
    .stats-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 5px 20px rgba(79, 172, 254, 0.3);
    }
    
    .stats-number {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00f2fe;
        margin: 0.5rem 0;
    }
    
    .stats-label {
        color: #b8b8d1;
        font-size: 0.95rem;
    }
    
    .order-card {
        background: rgba(255, 255, 255, 0.05);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .order-card:hover {
        border-color: #00f2fe;
        box-shadow: 0 5px 15px rgba(79, 172, 254, 0.2);
    }
    
    .order-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 1rem;
        padding-bottom: 1rem;
        border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    }
    
    .order-number {
        font-size: 1.2rem;
        font-weight: 600;
        color: #00f2fe;
    }
    
    .status-badge {
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: 500;
        font-size: 0.85rem;
    }
    
    .status-pending {
        background: rgba(255, 193, 7, 0.2);
        color: #ffc107;
        border: 1px solid #ffc107;
    }
    
    .status-progress {
        background: rgba(33, 150, 243, 0.2);
        color: #2196f3;
        border: 1px solid #2196f3;
    }
    
    .status-completed {
        background: rgba(76, 175, 80, 0.2);
        color: #4caf50;
        border: 1px solid #4caf50;
    }
    
    .status-cancelled {
        background: rgba(244, 67, 54, 0.2);
        color: #f44336;
        border: 1px solid #f44336;
    }
    
    .order-info {
        color: #b8b8d1;
        line-height: 1.8;
    }
    
    .order-info strong {
        color: #ffffff;
    }
    
    .stSelectbox label,
    .stTextInput label {
        color: #b8b8d1 !important;
        font-weight: 500 !important;
    }
    
    .stButton > button {
        background: linear-gradient(120deg, #4facfe 0%, #00f2fe 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 5px 15px rgba(79, 172, 254, 0.4) !important;
    }
    
    div[data-testid="stExpander"] {
        background: rgba(255, 255, 255, 0.03) !important;
        border: 1px solid rgba(255, 255, 255, 0.1) !important;
        border-radius: 10px !important;
    }
    
    div[data-testid="stExpander"] summary {
        color: #ffffff !important;
        font-weight: 500 !important;
    }
</style>
"""

st.markdown(custom_css, unsafe_allow_html=True)

if 'admin_authenticated' not in st.session_state:
    st.session_state.admin_authenticated = False

if not st.session_state.admin_authenticated:
    st.markdown('<div class="admin-header"><h1>🔐 Admin Login</h1><p>Masukkan kredensial admin untuk mengakses dashboard</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<div class="order-card">', unsafe_allow_html=True)
        username = st.text_input("Username", placeholder="admin")
        password = st.text_input("Password", type="password", placeholder="********")
        
        if st.button("🔓 Login", use_container_width=True):
            if username == "admin" and password == "mhfadev2025":
                st.session_state.admin_authenticated = True
                st.success("✅ Login berhasil! Mengalihkan ke dashboard...")
                st.rerun()
            else:
                st.error("❌ Username atau password salah!")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.info("💡 Default login: username=`admin`, password=`mhfadev2025`")

else:
    st.markdown('<div class="admin-header"><h1>📊 Admin Dashboard</h1><p>Kelola Pesanan Masuk - MHFADev</p></div>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([3, 1, 1])
    with col2:
        if st.button("🔄 Refresh Data", use_container_width=True):
            st.rerun()
    with col3:
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.admin_authenticated = False
            st.rerun()
    
    try:
        orders = get_all_orders()
        
        total_orders = len(orders)
        pending_orders = len([o for o in orders if o['status'] == 'Pending'])
        progress_orders = len([o for o in orders if o['status'] == 'In Progress'])
        completed_orders = len([o for o in orders if o['status'] == 'Completed'])
        
        st.markdown("### 📈 Statistik Pesanan")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.markdown(f'''
            <div class="stats-card">
                <div class="stats-label">Total Pesanan</div>
                <div class="stats-number">{total_orders}</div>
            </div>
            ''', unsafe_allow_html=True)
        
        with col2:
            st.markdown(f'''
            <div class="stats-card">
                <div class="stats-label">Pending</div>
                <div class="stats-number" style="color: #ffc107;">{pending_orders}</div>
            </div>
            ''', unsafe_allow_html=True)
        
        with col3:
            st.markdown(f'''
            <div class="stats-card">
                <div class="stats-label">In Progress</div>
                <div class="stats-number" style="color: #2196f3;">{progress_orders}</div>
            </div>
            ''', unsafe_allow_html=True)
        
        with col4:
            st.markdown(f'''
            <div class="stats-card">
                <div class="stats-label">Completed</div>
                <div class="stats-number" style="color: #4caf50;">{completed_orders}</div>
            </div>
            ''', unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### 📋 Daftar Pesanan")
        
        filter_col1, filter_col2 = st.columns(2)
        with filter_col1:
            status_filter = st.selectbox(
                "Filter Status",
                ["Semua", "Pending", "In Progress", "Completed", "Cancelled"]
            )
        with filter_col2:
            search_query = st.text_input("Cari (Nama/Email/Order Number)", placeholder="Ketik untuk mencari...")
        
        filtered_orders = orders
        if status_filter != "Semua":
            filtered_orders = [o for o in filtered_orders if o['status'] == status_filter]
        
        if search_query:
            search_lower = search_query.lower()
            filtered_orders = [o for o in filtered_orders if 
                             search_lower in o['nama'].lower() or 
                             search_lower in o['email'].lower() or 
                             search_lower in o['order_number'].lower()]
        
        if not filtered_orders:
            st.info("📭 Tidak ada pesanan yang ditemukan dengan filter ini.")
        else:
            for order in filtered_orders:
                status_class = {
                    'Pending': 'status-pending',
                    'In Progress': 'status-progress',
                    'Completed': 'status-completed',
                    'Cancelled': 'status-cancelled'
                }.get(order['status'], 'status-pending')
                
                st.markdown(f'''
                <div class="order-card">
                    <div class="order-header">
                        <div>
                            <div class="order-number">📦 {order['order_number']}</div>
                            <div style="color: #b8b8d1; font-size: 0.85rem; margin-top: 0.3rem;">
                                {order['created_at'].strftime('%d %B %Y, %H:%M WIB')}
                            </div>
                        </div>
                        <span class="status-badge {status_class}">{order['status']}</span>
                    </div>
                ''', unsafe_allow_html=True)
                
                col1, col2 = st.columns(2)
                with col1:
                    st.markdown(f'''
                    <div class="order-info">
                        <strong>👤 {order['nama']}</strong><br>
                        📧 {order['email']}<br>
                        📱 {order['no_hp']}<br>
                        {f"🏢 {order['perusahaan']}<br>" if order['perusahaan'] else ""}
                    </div>
                    ''', unsafe_allow_html=True)
                
                with col2:
                    st.markdown(f'''
                    <div class="order-info">
                        <strong>🎯 {order['tujuan_website']}</strong><br>
                        ⏰ {order['deadline']}<br>
                        💰 {order['budget_range']}<br>
                        💳 {order['payment_method']}
                    </div>
                    ''', unsafe_allow_html=True)
                
                with st.expander("📄 Detail Lengkap Pesanan"):
                    st.markdown(f"**Deskripsi Proyek:**\n{order['deskripsi_proyek']}")
                    st.markdown("---")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown(f"""
                        **Tema & Desain:**
                        - Tema Warna: {order['tema_warna']}
                        - Gaya Desain: {order['gaya_desain']}
                        - Layout: {order['layout_preference']}
                        - Referensi: {order['referensi_website'] if order['referensi_website'] else '-'}
                        
                        **Animasi:**
                        - Jenis: {order['animasi']}
                        - Kecepatan: {order['kecepatan_animasi']}
                        - Responsiveness: {order['responsiveness']}
                        """)
                    
                    with col2:
                        st.markdown(f"""
                        **Fitur & Timeline:**
                        - Fitur: {order['fitur_tambahan']}
                        - Deadline: {order['deadline']}
                        - Budget: {order['budget_range']}
                        
                        **Pembayaran:**
                        - Metode: {order['payment_method']}
                        - Sistem: {order['sistem_pembayaran']}
                        """)
                    
                    if order['catatan_tambahan']:
                        st.markdown(f"**Catatan Tambahan:**\n{order['catatan_tambahan']}")
                    
                    if order['uploaded_files']:
                        st.markdown(f"**📎 File Uploaded:**\n{order['uploaded_files']}")
                    
                    st.markdown("---")
                    
                    update_col1, update_col2 = st.columns([3, 1])
                    with update_col1:
                        new_status = st.selectbox(
                            "Update Status",
                            ["Pending", "In Progress", "Completed", "Cancelled"],
                            index=["Pending", "In Progress", "Completed", "Cancelled"].index(order['status']),
                            key=f"status_{order['id']}"
                        )
                    
                    with update_col2:
                        if st.button("💾 Update", key=f"update_{order['id']}"):
                            update_order_status(order['id'], new_status)
                            st.success(f"✅ Status diupdate ke: {new_status}")
                            st.rerun()
                
                st.markdown('</div>', unsafe_allow_html=True)
    
    except Exception as e:
        st.error(f"❌ Terjadi kesalahan: {str(e)}")
        st.info("Pastikan database sudah terkonfigurasi dengan benar.")
