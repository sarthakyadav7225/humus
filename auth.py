import bcrypt
import sqlite3
from typing import Optional, Dict

class AuthManager:
    @staticmethod
    def hash_password(password: str) -> str:
        """Hash password using bcrypt"""
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode(), hashed.encode())
    
    @staticmethod
    def get_user(username: str, db_path: str = "healthcare.db") -> Optional[Dict]:
        """Get user from database"""
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None
    
    @staticmethod
    def get_user_by_id(user_id: int, db_path: str = "healthcare.db") -> Optional[Dict]:
        """Get user by ID from database"""
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        user = cursor.fetchone()
        conn.close()
        return dict(user) if user else None
    
    @staticmethod
    def create_user(username: str, password: str, email: str, role: str, 
                   security_question: str, security_answer: str, 
                   db_path: str = "healthcare.db") -> bool:
        """Create new user"""
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            hashed_pwd = AuthManager.hash_password(password)
            cursor.execute("""
                INSERT INTO users (username, password, email, role, security_question, security_answer, verified)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (username, hashed_pwd, email, role, security_question, 
                  AuthManager.hash_password(security_answer), 0))
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            return False
    
    @staticmethod
    def verify_security_answer(username: str, answer: str, db_path: str = "healthcare.db") -> bool:
        """Verify security answer"""
        user = AuthManager.get_user(username, db_path)
        if user:
            return AuthManager.verify_password(answer, user['security_answer'])
        return False
    
    @staticmethod
    def reset_password(username: str, new_password: str, db_path: str = "healthcare.db") -> bool:
        """Reset user password"""
        try:
            conn = sqlite3.connect(db_path)
            cursor = conn.cursor()
            hashed_pwd = AuthManager.hash_password(new_password)
            cursor.execute("""
                UPDATE users SET password = ? WHERE username = ?
            """, (hashed_pwd, username))
            conn.commit()
            conn.close()
            return True
        except:
            return False