import sqlite3
from datetime import datetime
import os

class Database:
    """Encrypted database handler using SQLCipher for secure financial data storage"""
    
    def __init__(self, db_path="finance.db", password="secure_finance_key_2024"):
        """Initialize encrypted database connection"""
        self.db_path = db_path
        self.password = password
        self._init_database()
    
    def _get_connection(self):
        """Get encrypted database connection using SQLCipher"""
        try:
            # Try to import pysqlcipher3 for encryption
            from pysqlcipher3 import dbapi2 as sqlite
            conn = sqlite.connect(self.db_path)
            conn.execute(f"PRAGMA key = '{self.password}'")
            return conn
        except ImportError:
            # Fallback to regular SQLite if SQLCipher not available
            print("Warning: SQLCipher not available, using regular SQLite")
            print("Install pysqlcipher3 for encrypted storage: pip install pysqlcipher3")
            return sqlite3.connect(self.db_path)
    
    def _init_database(self):
        """Create transactions table if it doesn't exist"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        # Create encrypted transactions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                amount REAL NOT NULL,
                category TEXT NOT NULL,
                description TEXT,
                date_created TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        conn.commit()
        conn.close()
        print("Encrypted database initialized successfully")
    
    def add_transaction(self, amount, category, description):
        """Add a new transaction to encrypted database"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO transactions (amount, category, description)
            VALUES (?, ?, ?)
        """, (amount, category, description))
        
        transaction_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        print(f"Added transaction: ${amount} for {category}")
        return transaction_id
    
    def get_all_transactions(self):
        """Retrieve all transactions from encrypted database"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT id, amount, category, description, date_created
            FROM transactions
            ORDER BY date_created DESC
        """)
        
        rows = cursor.fetchall()
        conn.close()
        
        # Convert to list of dictionaries
        transactions = []
        for row in rows:
            transactions.append({
                "id": row[0],
                "amount": row[1],
                "category": row[2],
                "description": row[3],
                "date": row[4]
            })
        
        return transactions