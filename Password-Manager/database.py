import sqlite3
from typing import List
from models import PasswordEntry


class Database:
    """SQLite database manager for storing password entries"""
    
    def __init__(self, db_name: str = "data/passwords.db"):
        self.db_name = db_name
        self.connection = None
        self._ensure_directory_exists()
        self._connect()
        self._create_tables()

    def _ensure_directory_exists(self):
        """Ensure the data directory exists"""
        import os
        os.makedirs(os.path.dirname(self.db_name), exist_ok=True)

    def _connect(self):
        """Establish connection to the SQLite database"""
        self.connection = sqlite3.connect(self.db_name)
        self.connection.row_factory = sqlite3.Row

    def _create_tables(self):
        """Create the passwords table if it does not exist"""
        cursor = self.connection.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS passwords (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                website TEXT NOT NULL,
                username TEXT NOT NULL,
                encrypted_password TEXT NOT NULL,
                category TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
        ''')
        self.connection.commit()

    def add_entry(self, entry: PasswordEntry) -> int:
        """Insert a new password entry into the database"""
        cursor = self.connection.cursor()
        cursor.execute('''
            INSERT INTO passwords (website, username, encrypted_password, category, created_at)
            VALUES (?, ?, ?, ?, ?)
        ''', (entry.website, entry.username, entry.encrypted_password, entry.category, entry.created_at))
        self.connection.commit()
        return cursor.lastrowid

    def get_all_entries(self) -> List[PasswordEntry]:
        """Retrieve all password entries from the database"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM passwords ORDER BY created_at DESC')
        rows = cursor.fetchall()
        
        entries = []
        for row in rows:
            entry = PasswordEntry(
                id=row['id'],
                website=row['website'],
                username=row['username'],
                encrypted_password=row['encrypted_password'],
                category=row['category'],
                created_at=row['created_at']
            )
            entries.append(entry)
        return entries

    def search_by_website(self, website: str) -> List[PasswordEntry]:
        """Search for entries by website name (case-insensitive)"""
        cursor = self.connection.cursor()
        cursor.execute('SELECT * FROM passwords WHERE LOWER(website) LIKE ?', (f'%{website.lower()}%',))
        rows = cursor.fetchall()
        
        entries = []
        for row in rows:
            entry = PasswordEntry(
                id=row['id'],
                website=row['website'],
                username=row['username'],
                encrypted_password=row['encrypted_password'],
                category=row['category'],
                created_at=row['created_at']
            )
            entries.append(entry)
        return entries

    def delete_entry(self, entry_id: int) -> bool:
        """Delete a password entry by its ID"""
        cursor = self.connection.cursor()
        cursor.execute('DELETE FROM passwords WHERE id = ?', (entry_id,))
        self.connection.commit()
        return cursor.rowcount > 0

    def close(self):
        """Close the database connection"""
        if self.connection:
            self.connection.close()