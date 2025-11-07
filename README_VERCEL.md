# Panduan Deployment

## ⚠️ PENTING: Streamlit & Vercel

**Streamlit tidak dapat di-deploy langsung di Vercel** karena Streamlit membutuhkan long-running server process, sedangkan Vercel menggunakan serverless functions yang bersifat stateless.

## Rekomendasi Platform Deployment

### 1. **Streamlit Community Cloud** (Recommended - Gratis)

#### Kelebihan:
- Gratis untuk public repositories
- Native support untuk Streamlit
- Setup sangat mudah
- Auto-deploy dari GitHub
- Cocok untuk Streamlit apps

#### Langkah Deploy:
1. Push code ke GitHub repository
2. Login ke [share.streamlit.io](https://share.streamlit.io)
3. Klik "New app"
4. Pilih repository, branch, dan file `app.py`
5. Setup environment variables (secrets)
6. Deploy!

#### Environment Variables Setup:
Di Streamlit Cloud, buat file `secrets.toml`:
```toml
# Discord Notification
DISCORD_WEBHOOK_URL = "your_webhook_url"

# Payment Configuration
GOPAY_PHONE = "081234567890"
GOPAY_NAME = "MHFADev"
DANA_PHONE = "081234567890"
DANA_NAME = "MHFADev"

# Bank Configuration
BANK_NAME = "BCA"
BANK_ACCOUNT = "1234567890"
BANK_ACCOUNT_NAME = "PT. MHFADev Solutions"

# Database (Neon atau Supabase)
DATABASE_URL = "postgresql://..."
```

### 2. **Railway** (Recommended - Professional)

#### Kelebihan:
- Free tier tersedia ($5 credit/bulan)
- Support Streamlit natively
- Easy database integration
- Custom domains
- Professional-grade infrastructure

#### Langkah Deploy:
1. Login ke [railway.app](https://railway.app)
2. New Project → Deploy from GitHub repo
3. Railway auto-detect Streamlit
4. Add PostgreSQL database (1-click)
5. Set environment variables
6. Deploy!

### 3. **Heroku** (Alternative)

#### Kelebihan:
- Mature platform
- Good documentation
- Many add-ons available

#### File yang dibutuhkan:
```
Procfile:
web: streamlit run app.py --server.port=$PORT --server.address=0.0.0.0
```

### 4. **Render** (Alternative)

#### Kelebihan:
- Free tier tersedia
- Auto-deploy dari GitHub
- Built-in database support

## Database Options

### Option 1: Neon (PostgreSQL Serverless)
- Free tier: 0.5GB storage
- Compatible dengan Vercel projects
- Connection string format: `postgresql://...`
- Website: [neon.tech](https://neon.tech)

### Option 2: Supabase (PostgreSQL + More)
- Free tier: 500MB storage
- Additional features: Auth, Storage, Realtime
- Website: [supabase.com](https://supabase.com)

### Option 3: Railway PostgreSQL
- Included dalam Railway deployment
- Easy 1-click setup

## Environment Variables Yang Dibutuhkan

#### Discord Notification
```
DISCORD_WEBHOOK_URL=your_webhook_url_here
```

#### Payment Configuration
```
GOPAY_PHONE=081234567890
GOPAY_NAME=MHFADev
DANA_PHONE=081234567890
DANA_NAME=MHFADev
BANK_NAME=BCA
BANK_ACCOUNT=1234567890
BANK_ACCOUNT_NAME=PT. MHFADev Solutions
```

#### Database Configuration
```
DATABASE_URL=your_postgres_connection_string
```

## Fitur Utama

### Payment System
- **GoPay Deep Linking**: Tombol "Bayar" otomatis membuka aplikasi GoPay di mobile
- **DANA Deep Linking**: Tombol "Bayar" otomatis membuka aplikasi DANA di mobile  
- **QR Code Fallback**: QR code tersedia untuk desktop dan perangkat yang tidak support deep link
- **Device Detection**: Otomatis detect mobile/desktop untuk pengalaman optimal

### Form Dinamis
- Pilihan desain, animasi, dan fitur menyesuaikan dengan tujuan website
- E-Commerce: fokus pada fitur shopping cart, payment gateway, product catalog
- Landing Page: fokus pada conversion, CTA, newsletter
- Blog: fokus pada content management, commenting, SEO
- Dan lainnya...

### Responsive Design
- Mobile-first approach
- Optimal di semua ukuran layar
- Touch-friendly untuk mobile devices

## Troubleshooting

### Database Connection Error
- Pastikan DATABASE_URL sudah benar di environment variables
- Check bahwa Vercel Postgres sudah aktif

### Discord Notification Tidak Terkirim
- Verify DISCORD_WEBHOOK_URL sudah benar
- Test webhook URL di Discord

### Payment Deep Link Tidak Berfungsi
- Pastikan user menggunakan mobile device
- Check bahwa aplikasi GoPay/DANA sudah terinstall
- Fallback ke QR code otomatis tersedia

## Custom Domain
1. Beli domain di provider (Namecheap, GoDaddy, dll)
2. Di Vercel Dashboard → Settings → Domains
3. Tambahkan custom domain
4. Update DNS records sesuai instruksi Vercel

## Monitoring
- Vercel menyediakan analytics built-in
- Check function logs di Vercel Dashboard untuk debugging
- Real-time logs tersedia di deployment details

## Catatan Penting
- Streamlit tidak fully supported di Vercel (experimental)
- Alternative: Deploy di Streamlit Cloud, Railway, atau Heroku
- Untuk production-grade app, pertimbangkan FastAPI + React sebagai pengganti

## Support
Jika ada masalah, check:
1. Vercel deployment logs
2. Browser console untuk JavaScript errors
3. Database connection status
4. Environment variables configuration
