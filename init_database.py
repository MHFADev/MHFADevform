import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

def init_database():
    """Initialize database and create tables if they don't exist"""
    try:
        database_url = os.getenv('DATABASE_URL')
        if not database_url:
            print("❌ DATABASE_URL environment variable is not set")
            return False
        
        conn = psycopg2.connect(database_url)
        cursor = conn.cursor()
        
        create_table_query = """
        CREATE TABLE IF NOT EXISTS orders (
            id SERIAL PRIMARY KEY,
            order_number VARCHAR(50) UNIQUE NOT NULL,
            nama VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            no_hp VARCHAR(50) NOT NULL,
            perusahaan VARCHAR(255),
            tujuan_website VARCHAR(255) NOT NULL,
            deskripsi_proyek TEXT NOT NULL,
            tema_warna VARCHAR(255) NOT NULL,
            gaya_desain VARCHAR(255) NOT NULL,
            layout_preference VARCHAR(255) NOT NULL,
            referensi_website TEXT,
            animasi TEXT NOT NULL,
            kecepatan_animasi VARCHAR(50) NOT NULL,
            responsiveness VARCHAR(255) NOT NULL,
            fitur_tambahan TEXT,
            deadline VARCHAR(100) NOT NULL,
            budget_range VARCHAR(100) NOT NULL,
            catatan_tambahan TEXT,
            payment_method VARCHAR(100) NOT NULL,
            sistem_pembayaran VARCHAR(255) NOT NULL,
            status VARCHAR(50) DEFAULT 'Pending',
            uploaded_files TEXT,
            payment_proof TEXT,
            payment_phone VARCHAR(50),
            payment_amount DECIMAL(15,2),
            discord_notified BOOLEAN DEFAULT FALSE,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        
        cursor.execute(create_table_query)
        conn.commit()
        
        cursor.execute("SELECT COUNT(*) FROM orders;")
        count = cursor.fetchone()[0]
        
        cursor.close()
        conn.close()
        
        print(f"✅ Database initialized successfully!")
        print(f"📊 Current orders count: {count}")
        return True
        
    except Exception as e:
        print(f"❌ Error initializing database: {str(e)}")
        return False

if __name__ == "__main__":
    init_database()
