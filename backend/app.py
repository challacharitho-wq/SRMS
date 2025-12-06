from flask import Flask, request, jsonify
from flask_cors import CORS
from database import Database
from models import Student
import logging

# Initialize Flask app
app = Flask(__name__)
CORS(app)  # Enable CORS for frontend communication

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize database
db = Database()

@app.route('/')
def home():
    """Home endpoint"""
    return jsonify({
        'message': 'Student Record Management System API',
        'version': '1.0',
        'endpoints': {
            'GET /students': 'Get all students',
            'GET /students/<id>': 'Get student by ID',
            'POST /students': 'Add new student',
            'PUT /students/<id>': 'Update student',
            'DELETE /students/<id>': 'Delete student',
            'GET /students/search/<term>': 'Search students'
        }
    })

@app.route('/students', methods=['GET'])
def get_all_students():
    """Get all students"""
    try:
        students = db.get_all_students()
        return jsonify({
            'success': True,
            'count': len(students),
            'data': students
        }), 200
    except Exception as e:
        logger.error(f"Error fetching students: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/students/<student_id>', methods=['GET'])
def get_student(student_id):
    """Get student by ID"""
    try:
        student = db.get_student(student_id)
        if student:
            return jsonify({
                'success': True,
                'data': student
            }), 200
        else:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
    except Exception as e:
        logger.error(f"Error fetching student: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/students', methods=['POST'])
def add_student():
    """Add new student"""
    try:
        data = request.get_json()
        
        # Validate required fields
        if not data.get('id') or not data.get('name'):
            return jsonify({
                'success': False,
                'error': 'Student ID and Name are required'
            }), 400
        
        # Check if student ID already exists
        existing = db.get_student(data['id'])
        if existing:
            return jsonify({
                'success': False,
                'error': 'Student ID already exists'
            }), 409
        
        # Create student object
        student = Student(
            id=data['id'],
            name=data['name'],
            age=data.get('age'),
            grade=data.get('grade'),
            email=data.get('email'),
            phone=data.get('phone'),
            address=data.get('address')
        )
        
        # Add to database
        db.add_student(student)
        
        return jsonify({
            'success': True,
            'message': 'Student added successfully',
            'data': student.to_dict()
        }), 201
        
    except Exception as e:
        logger.error(f"Error adding student: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/students/<student_id>', methods=['PUT'])
def update_student(student_id):
    """Update student"""
    try:
        data = request.get_json()
        
        # Check if student exists
        existing = db.get_student(student_id)
        if not existing:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
        
        # Update student
        student = Student(
            id=student_id,
            name=data.get('name'),
            age=data.get('age'),
            grade=data.get('grade'),
            email=data.get('email'),
            phone=data.get('phone'),
            address=data.get('address')
        )
        
        db.update_student(student)
        
        return jsonify({
            'success': True,
            'message': 'Student updated successfully',
            'data': student.to_dict()
        }), 200
        
    except Exception as e:
        logger.error(f"Error updating student: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/students/<student_id>', methods=['DELETE'])
def delete_student(student_id):
    """Delete student"""
    try:
        # Check if student exists
        existing = db.get_student(student_id)
        if not existing:
            return jsonify({
                'success': False,
                'error': 'Student not found'
            }), 404
        
        # Delete student
        db.delete_student(student_id)
        
        return jsonify({
            'success': True,
            'message': 'Student deleted successfully'
        }), 200
        
    except Exception as e:
        logger.error(f"Error deleting student: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/students/search/<search_term>', methods=['GET'])
def search_students(search_term):
    """Search students by name, ID, or grade"""
    try:
        students = db.search_students(search_term)
        return jsonify({
            'success': True,
            'count': len(students),
            'data': students
        }), 200
    except Exception as e:
        logger.error(f"Error searching students: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/stats', methods=['GET'])
def get_statistics():
    """Get statistics about students"""
    try:
        students = db.get_all_students()
        total = len(students)
        
        # Calculate grade distribution
        grades = {}
        for student in students:
            grade = student.get('grade', 'Unknown')
            grades[grade] = grades.get(grade, 0) + 1
        
        return jsonify({
            'success': True,
            'data': {
                'total_students': total,
                'grade_distribution': grades
            }
        }), 200
    except Exception as e:
        logger.error(f"Error getting statistics: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)