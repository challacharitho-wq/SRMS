import sqlite3
import os
from models import Student

class Database:
    """Database handler for Student Record Management System"""
    
    def __init__(self, db_path='students.db'):
        """
        Initialize database connection
        
        Args:
            db_path (str): Path to SQLite database file
        """
        self.db_path = db_path
        self.init_database()
    
    def get_connection(self):
        """
        Create and return database connection
        
        Returns:
            sqlite3.Connection: Database connection object
        """
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    def init_database(self):
        """Create students table if it doesn't exist"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS students (
                id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                age INTEGER,
                grade TEXT,
                email TEXT,
                phone TEXT,
                address TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_student(self, student):
        """
        Add a new student to database
        
        Args:
            student (Student): Student object to add
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                INSERT INTO students (id, name, age, grade, email, phone, address)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                student.id,
                student.name,
                student.age,
                student.grade,
                student.email,
                student.phone,
                student.address
            ))
            
            conn.commit()
            conn.close()
            return True
        except sqlite3.IntegrityError:
            raise Exception("Student ID already exists")
        except Exception as e:
            raise Exception(f"Error adding student: {str(e)}")
    
    def get_student(self, student_id):
        """
        Get student by ID
        
        Args:
            student_id (str): Student ID
            
        Returns:
            dict: Student data or None if not found
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM students WHERE id = ?', (student_id,))
        row = cursor.fetchone()
        
        conn.close()
        
        if row:
            return dict(row)
        return None
    
    def get_all_students(self):
        """
        Get all students from database
        
        Returns:
            list: List of student dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM students ORDER BY name')
        rows = cursor.fetchall()
        
        conn.close()
        
        return [dict(row) for row in rows]
    
    def update_student(self, student):
        """
        Update existing student
        
        Args:
            student (Student): Student object with updated data
            
        Returns:
            bool: True if successful
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('''
                UPDATE students
                SET name = ?, age = ?, grade = ?, email = ?, phone = ?, address = ?
                WHERE id = ?
            ''', (
                student.name,
                student.age,
                student.grade,
                student.email,
                student.phone,
                student.address,
                student.id
            ))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            raise Exception(f"Error updating student: {str(e)}")
    
    def delete_student(self, student_id):
        """
        Delete student from database
        
        Args:
            student_id (str): Student ID to delete
            
        Returns:
            bool: True if successful
        """
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM students WHERE id = ?', (student_id,))
            
            conn.commit()
            conn.close()
            return True
        except Exception as e:
            raise Exception(f"Error deleting student: {str(e)}")
    
    def search_students(self, search_term):
        """
        Search students by name, ID, or grade
        
        Args:
            search_term (str): Search term
            
        Returns:
            list: List of matching student dictionaries
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        search_pattern = f'%{search_term}%'
        cursor.execute('''
            SELECT * FROM students
            WHERE id LIKE ? OR name LIKE ? OR grade LIKE ?
            ORDER BY name
        ''', (search_pattern, search_pattern, search_pattern))
        
        rows = cursor.fetchall()
        conn.close()
        
        return [dict(row) for row in rows]
    
    def count_students(self):
        """
        Get total number of students
        
        Returns:
            int: Total student count
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM students')
        count = cursor.fetchone()[0]
        
        conn.close()
        return count
    
    def clear_all(self):
        """Clear all students from database (use with caution!)"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM students')
        
        conn.commit()
        conn.close()