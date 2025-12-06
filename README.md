# Student Record Management System (SRMS)

A full-stack web application for managing student records with a clean, modern interface and RESTful API backend.

## 🚀 Features

- **Student Management**: Add, edit, delete, and search students
- **Real-time Search**: Filter students by name, ID, or grade
- **Clean UI**: Modern, responsive design with intuitive interface
- **Data Persistence**: SQLite database for reliable data storage
- **RESTful API**: Well-structured backend API
- **Statistics**: View student count and distribution

## 📁 Project Structure

```
SRMS/
├── backend/
│   ├── app.py              # Flask server and API endpoints
│   ├── models.py           # Student model class
│   ├── database.py         # Database operations
│   └── students.db         # SQLite database (auto-created)
├── frontend/
│   ├── index.html          # Main HTML page
│   ├── style.css           # Styling
│   └── script.js           # Frontend JavaScript
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Modern web browser

### Backend Setup

1. **Clone or download the project**
   ```bash
   cd SRMS
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask server**
   ```bash
   cd backend
   python app.py
   ```
   
   The server will start at `http://localhost:5000`

### Frontend Setup

1. **Open the frontend**
   - Simply open `frontend/index.html` in your web browser
   - Or use a local server (recommended):
   
   ```bash
   cd frontend
   # Using Python's built-in server
   python -m http.server 8000
   ```
   
   Then visit `http://localhost:8000`

## 📖 Usage

### Adding a Student
1. Fill in the student form on the left panel
2. Student ID and Name are required fields
3. Click "Add Student" button
4. Student will appear in the records list

### Editing a Student
1. Click the edit (pencil) icon on any student card
2. Form will populate with student data
3. Modify the fields as needed
4. Click "Update Student" button

### Deleting a Student
1. Click the delete (trash) icon on any student card
2. Confirm the deletion in the popup
3. Student will be removed from the database

### Searching Students
1. Use the search bar in the Student Records panel
2. Type name, ID, or grade to filter results
3. Results update in real-time

### Viewing Complete Database
1. Click the "Complete Database" section at the bottom
2. View all students in table format
3. Sort and manage records

## 🔌 API Endpoints

### Get All Students
```
GET /students
Response: { success: true, count: number, data: [...] }
```

### Get Student by ID
```
GET /students/<id>
Response: { success: true, data: {...} }
```

### Add New Student
```
POST /students
Body: { id, name, age?, grade?, email?, phone?, address? }
Response: { success: true, message: string, data: {...} }
```

### Update Student
```
PUT /students/<id>
Body: { name, age?, grade?, email?, phone?, address? }
Response: { success: true, message: string, data: {...} }
```

### Delete Student
```
DELETE /students/<id>
Response: { success: true, message: string }
```

### Search Students
```
GET /students/search/<term>
Response: { success: true, count: number, data: [...] }
```

### Get Statistics
```
GET /stats
Response: { success: true, data: { total_students, grade_distribution } }
```

## 🎨 Technologies Used

### Backend
- **Flask**: Python web framework
- **SQLite**: Lightweight database
- **Flask-CORS**: Cross-origin resource sharing

### Frontend
- **HTML5**: Structure
- **CSS3**: Styling with modern design
- **JavaScript**: Dynamic functionality
- **Lucide Icons**: Beautiful icon set

## 🔧 Configuration

### Changing API URL
If you host the backend on a different port or domain, update the API_URL in `frontend/script.js`:

```javascript
const API_URL = 'http://localhost:5000';  // Change this
```

### Database Location
By default, the database is created in the `backend/` directory. To change this, modify the `Database` initialization in `app.py`:

```python
db = Database('path/to/your/database.db')
```

## 🐛 Troubleshooting

### CORS Issues
If you get CORS errors, ensure Flask-CORS is installed:
```bash
pip install flask-cors
```

### Database Errors
If the database is corrupted, delete `students.db` and restart the server. A new database will be created automatically.

### Port Already in Use
If port 5000 is in use, change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Use different port
```

## 📝 Future Enhancements

- [ ] User authentication and authorization
- [ ] Export data to CSV/Excel
- [ ] Import bulk student data
- [ ] Advanced filtering and sorting
- [ ] Student profile pictures
- [ ] Grade/attendance tracking
- [ ] Report generation

## 👨‍💻 Author

Created for academic project

## 📄 License

This project is open source and available for educational purposes.

## 🤝 Contributing

Feel free to fork this project and submit pull requests for any improvements!

---

**Happy Coding! 🎓**
