import qrcode
import io
import base64
from datetime import datetime

def generate_qr_code_base64(data_string):
    """
    Generate QR code and return as base64 string for display in Streamlit
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data_string)
    qr.make(fit=True)
    
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Convert to base64
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode()
    
    return img_str

def generate_gopay_qr(phone_number, amount, order_number):
    """
    Generate GoPay QR code
    Format: gopay://pay?phone={phone}&amount={amount}&note={order_number}
    Note: This is a simplified format for demo. Real GoPay uses QRIS or their API.
    """
    # Format data untuk QR code
    qr_data = f"gopay://pay?phone={phone_number}&amount={amount}&note=Order-{order_number}"
    
    return {
        'qr_base64': generate_qr_code_base64(qr_data),
        'qr_data': qr_data,
        'display_text': f"Scan QR ini dengan GoPay untuk membayar Rp {amount:,}",
        'phone_number': phone_number,
        'amount': amount,
        'order_number': order_number,
        'method': 'GoPay'
    }

def generate_dana_qr(phone_number, amount, order_number):
    """
    Generate DANA QR code
    Format: dana://pay?phone={phone}&amount={amount}&note={order_number}
    Note: This is a simplified format for demo. Real DANA uses QRIS or their API.
    """
    # Format data untuk QR code
    qr_data = f"dana://pay?phone={phone_number}&amount={amount}&note=Order-{order_number}"
    
    return {
        'qr_base64': generate_qr_code_base64(qr_data),
        'qr_data': qr_data,
        'display_text': f"Scan QR ini dengan DANA untuk membayar Rp {amount:,}",
        'phone_number': phone_number,
        'amount': amount,
        'order_number': order_number,
        'method': 'DANA'
    }

def generate_qris_qr(merchant_id, amount, order_number):
    """
    Generate QRIS QR code (unified for all e-wallets)
    This is a simplified version. Real implementation would use payment gateway API.
    """
    # QRIS format lebih kompleks, ini hanya simulasi
    qr_data = f"00020101021226{len(merchant_id):02d}{merchant_id}5204{amount:010d}5802ID5915MHFADev6007Jakarta{order_number}6304"
    
    return {
        'qr_base64': generate_qr_code_base64(qr_data),
        'qr_data': qr_data,
        'display_text': f"Scan dengan QRIS (GoPay, DANA, OVO, dll) untuk membayar Rp {amount:,}",
        'merchant_id': merchant_id,
        'amount': amount,
        'order_number': order_number,
        'method': 'QRIS'
    }

def save_payment_proof(uploaded_file, order_number):
    """
    Save payment proof file to uploads directory
    Returns the file path
    """
    import os
    
    # Create uploads directory if not exists
    uploads_dir = "uploads/payment_proofs"
    os.makedirs(uploads_dir, exist_ok=True)
    
    # Generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    file_extension = uploaded_file.name.split('.')[-1]
    filename = f"{order_number}_{timestamp}.{file_extension}"
    filepath = os.path.join(uploads_dir, filename)
    
    # Save file
    with open(filepath, "wb") as f:
        f.write(uploaded_file.getbuffer())
    
    return filepath

def get_payment_info(payment_method):
    """
    Get payment information based on method
    Returns dict with account details
    """
    # This will be replaced with actual data from environment variables
    payment_info = {
        'GoPay': {
            'phone': '081234567890',  # Will be replaced with actual phone
            'name': 'MHFADev',
            'instructions': 'Scan QR code dengan aplikasi GoPay Anda atau kirim ke nomor di atas'
        },
        'DANA': {
            'phone': '081234567890',  # Will be replaced with actual phone
            'name': 'MHFADev',
            'instructions': 'Scan QR code dengan aplikasi DANA Anda atau kirim ke nomor di atas'
        },
        'Cash/Transfer Bank': {
            'bank': 'BCA',
            'account_number': '1234567890',  # Will be replaced with actual account
            'account_name': 'PT. MHFADev Solutions',
            'instructions': 'Transfer ke rekening di atas sesuai nominal yang tertera'
        }
    }
    
    return payment_info.get(payment_method, {})
