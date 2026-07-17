import sqlite3
import os
from datetime import datetime

DB_FILE = 'whatsapp_bot.db'

def init_db():
    """Initialize the database with required tables."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Messages table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS messages (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone_number TEXT NOT NULL,
            message_text TEXT NOT NULL,
            status TEXT DEFAULT 'active',
            mode TEXT DEFAULT 'normal',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            phone_number TEXT UNIQUE NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

def add_message(phone_number, message_text, status='active', mode='normal'):
    """Save a message to the database."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO messages (phone_number, message_text, status, mode)
        VALUES (?, ?, ?, ?)
    ''', (phone_number, message_text, status, mode))
    
    conn.commit()
    message_id = cursor.lastrowid
    conn.close()
    
    return message_id

def update_message_status(message_id, status):
    """Update the status of a message."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE messages
        SET status = ?, updated_at = CURRENT_TIMESTAMP
        WHERE id = ?
    ''', (status, message_id))
    
    conn.commit()
    conn.close()

def remove_message(message_id):
    """Remove a message from view (soft delete)."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE messages
        SET status = 'removed'
        WHERE id = ?
    ''', (message_id,))
    
    conn.commit()
    conn.close()

def get_active_messages(phone_number):
    """Get all active messages for a user."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, message_text, status, mode, created_at
        FROM messages
        WHERE phone_number = ? AND status != 'removed'
        ORDER BY created_at DESC
    ''', (phone_number,))
    
    messages = cursor.fetchall()
    conn.close()
    
    return messages

def set_user_mode(phone_number, mode):
    """Set the mode for a user (design, normal, etc)."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    # Ensure user exists
    cursor.execute('INSERT OR IGNORE INTO users (phone_number) VALUES (?)', (phone_number,))
    
    conn.commit()
    conn.close()

def get_message_by_id(message_id):
    """Get a specific message by ID."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, message_text, status, mode, created_at
        FROM messages
        WHERE id = ?
    ''', (message_id,))
    
    message = cursor.fetchone()
    conn.close()
    
    return message
