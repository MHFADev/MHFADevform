import psycopg2
import os
from datetime import datetime
import random
import string
from dotenv import load_dotenv

load_dotenv()

def get_db_connection():
    """Create and return a database connection"""
    database_url = os.getenv('DATABASE_URL')
    if not database_url:
        raise ValueError("DATABASE_URL environment variable is not set. Please configure your database connection.")
    return psycopg2.connect(database_url)

def generate_order_number():
    """Generate unique order number format: MHF-YYYYMMDD-XXXX"""
    date_str = datetime.now().strftime('%Y%m%d')
    random_str = ''.join(random.choices(string.digits, k=4))
    return f"MHF-{date_str}-{random_str}"

def insert_order(order_data):
    """Insert new order into database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    order_number = generate_order_number()
    
    query = """
        INSERT INTO orders (
            order_number, nama, email, no_hp, perusahaan,
            tujuan_website, deskripsi_proyek, tema_warna, gaya_desain,
            layout_preference, referensi_website, animasi, kecepatan_animasi,
            responsiveness, fitur_tambahan, deadline, budget_range,
            catatan_tambahan, payment_method, sistem_pembayaran, status
        ) VALUES (
            %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
        ) RETURNING id, order_number
    """
    
    values = (
        order_number,
        order_data['nama'],
        order_data['email'],
        order_data['no_hp'],
        order_data.get('perusahaan', ''),
        order_data['tujuan_website'],
        order_data['deskripsi_proyek'],
        order_data['tema_warna'],
        order_data['gaya_desain'],
        order_data['layout_preference'],
        order_data.get('referensi_website', ''),
        order_data['animasi'],
        order_data['kecepatan_animasi'],
        order_data['responsiveness'],
        order_data['fitur_tambahan'],
        order_data['deadline'],
        order_data['budget_range'],
        order_data.get('catatan_tambahan', ''),
        order_data['payment_method'],
        order_data['sistem_pembayaran'],
        'Pending'
    )
    
    cursor.execute(query, values)
    result = cursor.fetchone()
    conn.commit()
    cursor.close()
    conn.close()
    
    return {
        'id': result[0],
        'order_number': result[1]
    }

def get_all_orders():
    """Retrieve all orders from database"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT id, order_number, nama, email, no_hp, perusahaan,
               tujuan_website, deskripsi_proyek, tema_warna, gaya_desain,
               layout_preference, referensi_website, animasi, kecepatan_animasi,
               responsiveness, fitur_tambahan, deadline, budget_range,
               catatan_tambahan, payment_method, sistem_pembayaran, status,
               uploaded_files, payment_proof, payment_phone, payment_amount,
               discord_notified, created_at, updated_at
        FROM orders
        ORDER BY created_at DESC
    """
    
    cursor.execute(query)
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    
    orders = []
    for row in rows:
        orders.append({
            'id': row[0],
            'order_number': row[1],
            'nama': row[2],
            'email': row[3],
            'no_hp': row[4],
            'perusahaan': row[5],
            'tujuan_website': row[6],
            'deskripsi_proyek': row[7],
            'tema_warna': row[8],
            'gaya_desain': row[9],
            'layout_preference': row[10],
            'referensi_website': row[11],
            'animasi': row[12],
            'kecepatan_animasi': row[13],
            'responsiveness': row[14],
            'fitur_tambahan': row[15],
            'deadline': row[16],
            'budget_range': row[17],
            'catatan_tambahan': row[18],
            'payment_method': row[19],
            'sistem_pembayaran': row[20],
            'status': row[21],
            'uploaded_files': row[22],
            'payment_proof': row[23],
            'payment_phone': row[24],
            'payment_amount': row[25],
            'discord_notified': row[26],
            'created_at': row[27],
            'updated_at': row[28]
        })
    
    return orders

def update_order_status(order_id, new_status):
    """Update order status"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        UPDATE orders 
        SET status = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    
    cursor.execute(query, (new_status, order_id))
    conn.commit()
    cursor.close()
    conn.close()

def get_order_by_id(order_id):
    """Retrieve single order by ID"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT id, order_number, nama, email, no_hp, perusahaan,
               tujuan_website, deskripsi_proyek, tema_warna, gaya_desain,
               layout_preference, referensi_website, animasi, kecepatan_animasi,
               responsiveness, fitur_tambahan, deadline, budget_range,
               catatan_tambahan, payment_method, sistem_pembayaran, status,
               uploaded_files, payment_proof, payment_phone, payment_amount,
               discord_notified, created_at, updated_at
        FROM orders
        WHERE id = %s
    """
    
    cursor.execute(query, (order_id,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if row:
        return {
            'id': row[0],
            'order_number': row[1],
            'nama': row[2],
            'email': row[3],
            'no_hp': row[4],
            'perusahaan': row[5],
            'tujuan_website': row[6],
            'deskripsi_proyek': row[7],
            'tema_warna': row[8],
            'gaya_desain': row[9],
            'layout_preference': row[10],
            'referensi_website': row[11],
            'animasi': row[12],
            'kecepatan_animasi': row[13],
            'responsiveness': row[14],
            'fitur_tambahan': row[15],
            'deadline': row[16],
            'budget_range': row[17],
            'catatan_tambahan': row[18],
            'payment_method': row[19],
            'sistem_pembayaran': row[20],
            'status': row[21],
            'uploaded_files': row[22],
            'payment_proof': row[23],
            'payment_phone': row[24],
            'payment_amount': row[25],
            'discord_notified': row[26],
            'created_at': row[27],
            'updated_at': row[28]
        }
    return None

def get_order_by_number(order_number):
    """Retrieve single order by order number"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        SELECT id, order_number, nama, email, no_hp, perusahaan,
               tujuan_website, deskripsi_proyek, tema_warna, gaya_desain,
               layout_preference, referensi_website, animasi, kecepatan_animasi,
               responsiveness, fitur_tambahan, deadline, budget_range,
               catatan_tambahan, payment_method, sistem_pembayaran, status,
               uploaded_files, payment_proof, payment_phone, payment_amount,
               discord_notified, created_at, updated_at
        FROM orders
        WHERE order_number = %s
    """
    
    cursor.execute(query, (order_number,))
    row = cursor.fetchone()
    cursor.close()
    conn.close()
    
    if row:
        return {
            'id': row[0],
            'order_number': row[1],
            'nama': row[2],
            'email': row[3],
            'no_hp': row[4],
            'perusahaan': row[5],
            'tujuan_website': row[6],
            'deskripsi_proyek': row[7],
            'tema_warna': row[8],
            'gaya_desain': row[9],
            'layout_preference': row[10],
            'referensi_website': row[11],
            'animasi': row[12],
            'kecepatan_animasi': row[13],
            'responsiveness': row[14],
            'fitur_tambahan': row[15],
            'deadline': row[16],
            'budget_range': row[17],
            'catatan_tambahan': row[18],
            'payment_method': row[19],
            'sistem_pembayaran': row[20],
            'status': row[21],
            'uploaded_files': row[22],
            'payment_proof': row[23],
            'payment_phone': row[24],
            'payment_amount': row[25],
            'discord_notified': row[26],
            'created_at': row[27],
            'updated_at': row[28]
        }
    return None

def update_uploaded_files(order_id, file_paths):
    """Update uploaded files for an order"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        UPDATE orders 
        SET uploaded_files = %s, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    
    cursor.execute(query, (file_paths, order_id))
    conn.commit()
    cursor.close()
    conn.close()

def update_payment_info(order_id, payment_proof_path, payment_phone, payment_amount):
    """Update payment information for an order"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        UPDATE orders 
        SET payment_proof = %s, 
            payment_phone = %s,
            payment_amount = %s,
            status = 'Payment Submitted',
            updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    
    cursor.execute(query, (payment_proof_path, payment_phone, payment_amount, order_id))
    conn.commit()
    cursor.close()
    conn.close()

def mark_discord_notified(order_id):
    """Mark order as notified to Discord"""
    conn = get_db_connection()
    cursor = conn.cursor()
    
    query = """
        UPDATE orders 
        SET discord_notified = TRUE, updated_at = CURRENT_TIMESTAMP
        WHERE id = %s
    """
    
    cursor.execute(query, (order_id,))
    conn.commit()
    cursor.close()
    conn.close()
