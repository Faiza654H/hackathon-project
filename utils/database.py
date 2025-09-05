import sqlite3
import json
from datetime import datetime
import streamlit as st

def get_connection():
    """Get database connection"""
    return sqlite3.connect('career_advisor.db', check_same_thread=False)

def init_database():
    """Initialize database with required tables"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # User profiles table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            email TEXT,
            phone TEXT,
            skills TEXT,
            education TEXT,
            experience_years INTEGER,
            location TEXT,
            interests TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Career suggestions history
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS career_suggestions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            suggestions TEXT,
            feedback TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES user_profiles (id)
        )
    ''')
    
    # Resume history
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS resume_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            template_name TEXT,
            content TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES user_profiles (id)
        )
    ''')
    
    # Interview sessions
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS interview_sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            role TEXT,
            questions TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES user_profiles (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def save_user_profile(user_id, profile_data):
    """Save or update user profile"""
    conn = get_connection()
    cursor = conn.cursor()
    
    # Check if profile exists
    cursor.execute('SELECT id FROM user_profiles WHERE id = ?', (user_id,))
    exists = cursor.fetchone()
    
    if exists:
        # Update existing profile
        cursor.execute('''
            UPDATE user_profiles 
            SET name = ?, email = ?, phone = ?, skills = ?, education = ?, 
                experience_years = ?, location = ?, interests = ?, updated_at = ?
            WHERE id = ?
        ''', (
            profile_data['name'], profile_data['email'], profile_data['phone'],
            profile_data['skills'], profile_data['education'], profile_data['experience_years'],
            profile_data['location'], profile_data['interests'], datetime.now(), user_id
        ))
    else:
        # Insert new profile
        cursor.execute('''
            INSERT INTO user_profiles 
            (id, name, email, phone, skills, education, experience_years, location, interests)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            user_id, profile_data['name'], profile_data['email'], profile_data['phone'],
            profile_data['skills'], profile_data['education'], profile_data['experience_years'],
            profile_data['location'], profile_data['interests']
        ))
    
    conn.commit()
    conn.close()

def get_user_profile(user_id):
    """Get user profile by ID"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM user_profiles WHERE id = ?', (user_id,))
    row = cursor.fetchone()
    conn.close()
    
    if row:
        columns = [description[0] for description in cursor.description]
        return dict(zip(columns, row))
    return None

def save_career_suggestions(user_id, suggestions, feedback=None):
    """Save career suggestions to history"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO career_suggestions (user_id, suggestions, feedback)
        VALUES (?, ?, ?)
    ''', (user_id, json.dumps(suggestions), feedback))
    
    conn.commit()
    conn.close()

def get_career_suggestions_history(user_id):
    """Get career suggestions history for user"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT suggestions, feedback, created_at 
        FROM career_suggestions 
        WHERE user_id = ? 
        ORDER BY created_at DESC
    ''', (user_id,))
    
    results = cursor.fetchall()
    conn.close()
    
    history = []
    for row in results:
        history.append({
            'suggestions': json.loads(row[0]),
            'feedback': row[1],
            'created_at': row[2]
        })
    
    return history

def save_resume(user_id, template_name, content):
    """Save resume to history"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO resume_history (user_id, template_name, content)
        VALUES (?, ?, ?)
    ''', (user_id, template_name, content))
    
    conn.commit()
    conn.close()

def save_interview_session(user_id, role, questions):
    """Save interview session"""
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO interview_sessions (user_id, role, questions)
        VALUES (?, ?, ?)
    ''', (user_id, role, json.dumps(questions)))
    
    conn.commit()
    conn.close()

def get_user_activity_stats(user_id):
    """Get user activity statistics"""
    conn = get_connection()
    cursor = conn.cursor()
    
    stats = {}
    
    # Career suggestions count
    cursor.execute('SELECT COUNT(*) FROM career_suggestions WHERE user_id = ?', (user_id,))
    stats['career_suggestions'] = cursor.fetchone()[0]
    
    # Resume count
    cursor.execute('SELECT COUNT(*) FROM resume_history WHERE user_id = ?', (user_id,))
    stats['resumes'] = cursor.fetchone()[0]
    
    # Interview sessions count
    cursor.execute('SELECT COUNT(*) FROM interview_sessions WHERE user_id = ?', (user_id,))
    stats['interview_sessions'] = cursor.fetchone()[0]
    
    conn.close()
    return stats
