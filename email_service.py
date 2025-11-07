from datetime import datetime
import os

def send_order_confirmation_email(order_data, order_number):
    """
    Send order confirmation email to client
    In production, this would use actual email service like SendGrid, AWS SES, etc.
    For now, we log the email content to a file
    """
    email_content = f"""
====================================================================
                    KONFIRMASI PESANAN - MHFADev
====================================================================

Tanggal: {datetime.now().strftime('%d %B %Y, %H:%M WIB')}
Nomor Pesanan: {order_number}

--------------------------------------------------------------------
INFORMASI KLIEN
--------------------------------------------------------------------
Nama: {order_data['nama']}
Email: {order_data['email']}
No WhatsApp: {order_data['no_hp']}
Perusahaan: {order_data.get('perusahaan', '-')}

--------------------------------------------------------------------
DETAIL PROYEK
--------------------------------------------------------------------
Tujuan Website: {order_data['tujuan_website']}
Deskripsi: {order_data['deskripsi_proyek']}

Tema Warna: {order_data['tema_warna']}
Gaya Desain: {order_data['gaya_desain']}
Layout: {order_data['layout_preference']}
Referensi: {order_data.get('referensi_website', '-')}

Animasi: {order_data['animasi']}
Kecepatan Animasi: {order_data['kecepatan_animasi']}
Responsiveness: {order_data['responsiveness']}

Fitur Tambahan: {order_data['fitur_tambahan']}
Timeline: {order_data['deadline']}
Budget Range: {order_data['budget_range']}

Catatan Tambahan: {order_data.get('catatan_tambahan', '-')}

--------------------------------------------------------------------
PEMBAYARAN
--------------------------------------------------------------------
Metode Pembayaran: {order_data['payment_method']}
Sistem Pembayaran: {order_data['sistem_pembayaran']}

====================================================================
                        LANGKAH SELANJUTNYA
====================================================================

1. Tim kami akan menghubungi Anda via WhatsApp dalam 1x24 jam
2. Diskusi detail proyek dan estimasi harga final
3. Konfirmasi pembayaran dan mulai pengerjaan
4. Review dan revisi sesuai kebutuhan
5. Delivery website yang siap diluncurkan

Terima kasih telah mempercayai MHFADev!

--------------------------------------------------------------------
Kontak Kami:
Email: contact@mhfadev.com
WhatsApp: +62 812-3456-7890
Website: www.mhfadev.com
====================================================================
"""
    
    os.makedirs('email_logs', exist_ok=True)
    log_file = f"email_logs/order_{order_number}.txt"
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(email_content)
    
    return True

def send_admin_notification(order_data, order_number):
    """
    Send notification to admin about new order
    """
    email_content = f"""
====================================================================
               🚨 PESANAN BARU MASUK - MHFADev Admin
====================================================================

Tanggal: {datetime.now().strftime('%d %B %Y, %H:%M WIB')}
Nomor Pesanan: {order_number}

--------------------------------------------------------------------
INFORMASI KLIEN
--------------------------------------------------------------------
Nama: {order_data['nama']}
Email: {order_data['email']}
No WhatsApp: {order_data['no_hp']}
Perusahaan: {order_data.get('perusahaan', '-')}

--------------------------------------------------------------------
RINGKASAN PROYEK
--------------------------------------------------------------------
Tujuan: {order_data['tujuan_website']}
Timeline: {order_data['deadline']}
Budget: {order_data['budget_range']}
Payment: {order_data['payment_method']} - {order_data['sistem_pembayaran']}

Tema: {order_data['tema_warna']}
Gaya: {order_data['gaya_desain']}
Layout: {order_data['layout_preference']}

Fitur: {order_data['fitur_tambahan']}

--------------------------------------------------------------------
ACTION REQUIRED
--------------------------------------------------------------------
1. Hubungi klien via WhatsApp: {order_data['no_hp']}
2. Konfirmasi detail proyek dan estimasi harga
3. Update status pesanan di dashboard admin

====================================================================
"""
    
    os.makedirs('email_logs', exist_ok=True)
    log_file = f"email_logs/admin_notification_{order_number}.txt"
    with open(log_file, 'w', encoding='utf-8') as f:
        f.write(email_content)
    
    return True
