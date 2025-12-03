import sqlite3
from datetime import datetime

class DatabaseManager:
    @staticmethod
    def initialize_db(db_path: str = "healthcare.db"):
        """Initialize database with all required tables"""
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                role TEXT NOT NULL,
                security_question TEXT,
                security_answer TEXT,
                verified INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Appointments table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS appointments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                appointment_date TEXT NOT NULL,
                appointment_time TEXT NOT NULL,
                reason TEXT NOT NULL,
                status TEXT DEFAULT 'pending',
                notes TEXT,
                doctor_assigned TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users (id)
            )
        """)
        
        conn.commit()
        conn.close()
    
    @staticmethod
    def create_appointment(user_id: int, date: str, time: str, reason: str, 
                          db_path: str = "healthcare.db") -> bool:
        """Create appointment request"""
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO appointments (user_id, appointment_date, appointment_time, reason, status)
                VALUES (?, ?, ?, ?, 'pending')
            """, (user_id, date, time, reason))
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False
    
    @staticmethod
    def get_pending_appointments(db_path: str = "healthcare.db"):
        """Get all pending appointment requests"""
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.id, a.user_id, u.username, u.email, a.appointment_date, 
                   a.appointment_time, a.reason, a.status, a.created_at
            FROM appointments a
            JOIN users u ON a.user_id = u.id
            WHERE a.status = 'pending'
            ORDER BY a.created_at DESC
        """)
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]
    
    @staticmethod
    def get_all_appointments(db_path: str = "healthcare.db"):
        """Get all appointments"""
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT a.id, a.user_id, u.username, u.email, a.appointment_date, 
                   a.appointment_time, a.reason, a.status, a.doctor_assigned, a.created_at
            FROM appointments a
            JOIN users u ON a.user_id = u.id
            ORDER BY a.created_at DESC
        """)
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]
    
    @staticmethod
    def get_user_appointments(user_id: int, db_path: str = "healthcare.db"):
        """Get user's appointments"""
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("""
            SELECT * FROM appointments
            WHERE user_id = ?
            ORDER BY appointment_date DESC, appointment_time DESC
        """, (user_id,))
        results = cursor.fetchall()
        conn.close()
        return [dict(row) for row in results]
    
    @staticmethod
    def approve_appointment(appointment_id: int, doctor: str = "Dr. Not Assigned", 
                           db_path: str = "healthcare.db") -> bool:
        """Approve appointment"""
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE appointments SET status = 'approved', doctor_assigned = ?
                WHERE id = ?
            """, (doctor, appointment_id))
            conn.commit()
            conn.close()
            return True
        except:
            return False
    
    @staticmethod
    def reject_appointment(appointment_id: int, db_path: str = "healthcare.db") -> bool:
        """Reject appointment"""
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE appointments SET status = 'rejected'
                WHERE id = ?
            """, (appointment_id,))
            conn.commit()
            conn.close()
            return True
        except:
            return False