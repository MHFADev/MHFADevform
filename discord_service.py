import os
import requests
from datetime import datetime

def get_discord_webhook_url():
    """
    Get Discord webhook URL from environment variables
    Compatible with Vercel deployment - checks multiple possible env var names
    """
    webhook_url = (
        os.getenv('DISCORD_WEBHOOK_URL') or 
        os.getenv('DISCORD_WEBHOOK') or 
        os.getenv('WEBHOOK_URL') or
        ''
    )
    
    if not webhook_url:
        print("Warning: No Discord webhook URL found in environment variables.")
        print("Please set DISCORD_WEBHOOK_URL in your Vercel environment settings.")
    
    return webhook_url

def send_discord_order_notification(order_data, order_number, payment_proof_url=None):
    """
    Send formatted order notification to Discord channel
    """
    webhook_url = get_discord_webhook_url()
    
    if not webhook_url:
        print("Warning: DISCORD_WEBHOOK_URL not set. Skipping Discord notification.")
        return False
    
    # Format budget untuk display yang lebih rapi
    budget = order_data.get('budget_range', 'Tidak disebutkan')
    
    # Buat embed yang keren dan informatif
    embed = {
        "title": "🚀 Pesanan Baru - MHFADev",
        "description": f"**Nomor Order:** `{order_number}`",
        "color": 0x4FACFE,  # Warna biru cyan
        "fields": [
            {
                "name": "👤 Informasi Klien",
                "value": f"**Nama:** {order_data.get('nama', '-')}\n"
                         f"**Email:** {order_data.get('email', '-')}\n"
                         f"**WhatsApp:** {order_data.get('no_hp', '-')}\n"
                         f"**Perusahaan:** {order_data.get('perusahaan', '-') or 'Tidak ada'}",
                "inline": False
            },
            {
                "name": "🎯 Detail Proyek",
                "value": f"**Tujuan:** {order_data.get('tujuan_website', '-')}\n"
                         f"**Deskripsi:** {order_data.get('deskripsi_proyek', '-')[:200]}{'...' if len(order_data.get('deskripsi_proyek', '')) > 200 else ''}",
                "inline": False
            },
            {
                "name": "🎨 Tema & Desain",
                "value": f"**Tema Warna:** {order_data.get('tema_warna', '-')}\n"
                         f"**Gaya Desain:** {order_data.get('gaya_desain', '-')}\n"
                         f"**Layout:** {order_data.get('layout_preference', '-')}",
                "inline": True
            },
            {
                "name": "✨ Animasi & Responsif",
                "value": f"**Animasi:** {order_data.get('animasi', '-')[:100]}{'...' if len(order_data.get('animasi', '')) > 100 else ''}\n"
                         f"**Kecepatan:** {order_data.get('kecepatan_animasi', '-')}\n"
                         f"**Responsiveness:** {order_data.get('responsiveness', '-')}",
                "inline": True
            },
            {
                "name": "⚡ Fitur Tambahan",
                "value": order_data.get('fitur_tambahan', 'Tidak ada')[:150] + ('...' if len(order_data.get('fitur_tambahan', '')) > 150 else ''),
                "inline": False
            },
            {
                "name": "📅 Timeline & Budget",
                "value": f"**Deadline:** {order_data.get('deadline', '-')}\n"
                         f"**Budget Range:** {budget}",
                "inline": True
            },
            {
                "name": "💳 Pembayaran",
                "value": f"**Metode:** {order_data.get('payment_method', '-')}\n"
                         f"**Sistem:** {order_data.get('sistem_pembayaran', '-')}",
                "inline": True
            }
        ],
        "footer": {
            "text": "MHFADev - Professional Website Development"
        },
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Tambahkan field untuk catatan tambahan jika ada
    if order_data.get('catatan_tambahan'):
        embed["fields"].append({
            "name": "📝 Catatan Tambahan",
            "value": order_data.get('catatan_tambahan', '-')[:300],
            "inline": False
        })
    
    # Tambahkan field untuk referensi website jika ada
    if order_data.get('referensi_website'):
        embed["fields"].append({
            "name": "🔗 Referensi Website",
            "value": order_data.get('referensi_website'),
            "inline": False
        })
    
    # Tambahkan informasi bukti transfer jika ada
    if payment_proof_url:
        embed["fields"].append({
            "name": "✅ Bukti Transfer",
            "value": "Bukti transfer telah diupload (lihat attachment)",
            "inline": False
        })
        embed["image"] = {
            "url": payment_proof_url
        }
    
    # Payload untuk Discord webhook
    payload = {
        "username": "MHFADev Bot",
        "avatar_url": "https://cdn-icons-png.flaticon.com/512/2111/2111628.png",
        "embeds": [embed]
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        
        if response.status_code == 204:
            print(f"✓ Discord notification sent successfully for order {order_number}")
            return True
        else:
            print(f"✗ Discord notification failed: {response.status_code} - {response.text}")
            return False
            
    except Exception as e:
        print(f"✗ Error sending Discord notification: {str(e)}")
        return False

def send_discord_payment_confirmation(order_number, payment_data, proof_url=None):
    """
    Send payment confirmation to Discord
    """
    webhook_url = get_discord_webhook_url()
    
    if not webhook_url:
        print("Warning: DISCORD_WEBHOOK_URL not set. Skipping Discord notification.")
        return False
    
    embed = {
        "title": "💰 Konfirmasi Pembayaran",
        "description": f"Pembayaran untuk order **{order_number}** telah diterima!",
        "color": 0x00FF88,  # Warna hijau
        "fields": [
            {
                "name": "📋 Detail Pembayaran",
                "value": f"**Metode:** {payment_data.get('payment_method', '-')}\n"
                         f"**Jumlah:** Rp {payment_data.get('amount', 0):,}\n"
                         f"**Status:** ✅ Berhasil",
                "inline": False
            },
            {
                "name": "👤 Customer",
                "value": f"**Nama:** {payment_data.get('customer_name', '-')}\n"
                         f"**No HP:** {payment_data.get('customer_phone', '-')}",
                "inline": True
            }
        ],
        "footer": {
            "text": "MHFADev Payment System"
        },
        "timestamp": datetime.utcnow().isoformat()
    }
    
    # Tambahkan bukti transfer jika ada
    if proof_url:
        embed["fields"].append({
            "name": "📎 Bukti Transfer",
            "value": "Lihat bukti transfer di attachment",
            "inline": False
        })
        embed["image"] = {
            "url": proof_url
        }
    
    payload = {
        "username": "MHFADev Payment Bot",
        "avatar_url": "https://cdn-icons-png.flaticon.com/512/891/891462.png",
        "embeds": [embed]
    }
    
    try:
        response = requests.post(webhook_url, json=payload, timeout=10)
        
        if response.status_code == 204:
            print(f"✓ Discord payment notification sent for order {order_number}")
            return True
        else:
            print(f"✗ Discord payment notification failed: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"✗ Error sending Discord payment notification: {str(e)}")
        return False
