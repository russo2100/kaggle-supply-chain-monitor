import sqlite3
import os

# ponytail: YAGNI - using stdlib sqlite3 instead of SQLAlchemy or heavy ORMs for a simple MCP demo. Lazy means efficient.
DB_PATH = 'erp_database.sqlite'

def setup_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    c.execute('''
        CREATE TABLE inventory (
            item_id TEXT PRIMARY KEY,
            name TEXT,
            quantity INTEGER,
            min_threshold INTEGER,
            supplier_id TEXT
        )
    ''')
    
    c.execute('''
        CREATE TABLE suppliers (
            supplier_id TEXT PRIMARY KEY,
            name TEXT,
            location TEXT,
            lead_time_days INTEGER,
            status TEXT
        )
    ''')
    
    # Mock data
    inventory_data = [
        ('CHIP-01', 'Microcontroller ARM Cortex-M4', 1200, 500, 'SUP-TW-01'),
        ('BATT-02', 'Li-Ion Battery Pack 5000mAh', 300, 400, 'SUP-CN-02'), # Under threshold!
        ('SENS-03', 'Optical Sensor Module', 800, 200, 'SUP-JP-03'),
    ]
    
    supplier_data = [
        ('SUP-TW-01', 'Taiwan Semiconductor Mfg', 'Taipei, Taiwan', 14, 'ACTIVE'),
        ('SUP-CN-02', 'Shenzhen Power Co', 'Shenzhen, China', 7, 'ACTIVE'),
        ('SUP-JP-03', 'Tokyo Optics', 'Tokyo, Japan', 10, 'ACTIVE'),
        ('SUP-MX-04', 'Mexico Alternative Mfg', 'Monterrey, Mexico', 5, 'STANDBY'),
    ]
    
    c.executemany('INSERT INTO inventory VALUES (?,?,?,?,?)', inventory_data)
    c.executemany('INSERT INTO suppliers VALUES (?,?,?,?,?)', supplier_data)
    
    conn.commit()
    conn.close()
    print("DB initialized successfully.")

if __name__ == "__main__":
    setup_db()
