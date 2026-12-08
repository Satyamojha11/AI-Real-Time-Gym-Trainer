import sqlite3

def init_auth_db():
    """Database aur users table ko set karne ke liye function"""
    conn = sqlite3.connect("gym_trainer.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def signup_user(name, email, password):
    """Naye user ko database mein register karne ka function"""
    try:
        conn = sqlite3.connect("gym_trainer.db")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO users (username, email, password) VALUES (?, ?, ?)", 
            (name, email, password)
        )
        conn.commit()
        user_id = cursor.lastrowid
        conn.close()
        
        # Sahi Dictionary format return kar rahe hain jisme 'name' key hai
        return True, {"id": user_id, "name": name, "email": email}
    except sqlite3.IntegrityError:
        conn.close()
        return False, "Email already registered!"

def login_user(email, password):
    """User login check karne ka function"""
    conn = sqlite3.connect("gym_trainer.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, username, email FROM users WHERE email = ? AND password = ?", 
        (email, password)
    )
    user = cursor.fetchone()
    conn.close()
    
    if user:
        # Puraane tuple (user[0], user[1]) ko proper dictionary mein convert kiya
        return True, {"id": user[0], "name": user[1], "email": user[2]}
    return False, "Invalid email or password!"
