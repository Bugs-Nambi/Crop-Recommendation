import sqlite3

# 1. DEFINE the function first
def populate_tn_districts():
    conn = sqlite3.connect('agriculture.db')
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS district_soil_data (
            district_name TEXT PRIMARY KEY,
            avg_n INTEGER,
            avg_p INTEGER,
            avg_k INTEGER,
            avg_ph REAL,
            avg_rainfall REAL
        )
    ''')

    tn_districts_data = [
        ('Ariyalur', 110, 48, 38, 7.2, 950),
        ('Chennai', 105, 52, 34, 7.0, 1150),
        ('Coimbatore', 112, 55, 42, 6.8, 850),
        ('Cuddalore', 125, 45, 36, 6.5, 1200),
        ('Dharmapuri', 95, 40, 32, 7.4, 800),
        ('Dindigul', 108, 44, 40, 7.1, 850),
        ('Erode', 115, 58, 45, 6.9, 750),
        ('Kanchipuram', 109, 49, 37, 7.1, 1100),
        ('Kanyakumari', 130, 60, 50, 5.5, 1400),
        ('Karur', 100, 42, 35, 7.6, 650),
        ('Krishnagiri', 98, 43, 33, 7.2, 850),
        ('Madurai', 118, 50, 41, 7.3, 850),
        ('Nagapattinam', 122, 46, 38, 7.5, 1300),
        ('Namakkal', 104, 52, 39, 7.0, 750),
        ('Nilgiris', 140, 65, 55, 5.0, 1600),
        ('Perambalur', 105, 45, 36, 7.4, 850),
        ('Pudukkottai', 110, 48, 34, 6.8, 900),
        ('Ramanathapuram', 90, 35, 30, 8.2, 750),
        ('Salem', 102, 54, 42, 6.7, 950),
        ('Sivaganga', 108, 47, 33, 7.0, 850),
        ('Thanjavur', 124, 62, 46, 6.5, 950),
        ('Theni', 114, 56, 43, 6.9, 800),
        ('Thoothukudi', 95, 38, 32, 7.8, 700),
        ('Tiruchirappalli', 116, 51, 40, 7.2, 800),
        ('Tirunelveli', 112, 50, 39, 7.5, 850),
        ('Tiruvallur', 106, 48, 35, 7.1, 1100),
        ('Tiruvannamalai', 102, 45, 34, 7.0, 1000),
        ('Tiruvarur', 126, 60, 44, 6.6, 1200),
        ('Vellore', 100, 42, 36, 7.3, 900),
        ('Viluppuram', 108, 46, 37, 7.0, 1050),
        ('Virudhunagar', 98, 40, 31, 7.9, 800),
        ('Tiruppur', 110, 53, 44, 7.1, 650)
    ]

    cursor.executemany('''
        INSERT OR REPLACE INTO district_soil_data 
        (district_name, avg_n, avg_p, avg_k, avg_ph, avg_rainfall)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', tn_districts_data)

    conn.commit()
    print(f"Successfully loaded {len(tn_districts_data)} districts.")
    conn.close()

# 2. CALL the function at the bottom
if __name__ == "__main__":
    populate_tn_districts()