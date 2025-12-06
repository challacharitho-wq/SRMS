// API Configuration
const API_URL = 'http://localhost:5000';

// Global state
let students = [];
let editingId = null;

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    loadStudents();
});

// API Functions
async function apiRequest(endpoint, method = 'GET', data = null) {
    try {
        const options = {
            method,
            headers: {
                'Content-Type': 'application/json',
            }
        };

        if (data) {
            options.body = JSON.stringify(data);
        }

        const response = await fetch(`${API_URL}${endpoint}`, options);
        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.error || 'Something went wrong');
        }

        return result;
    } catch (error) {
        console.error('API Error:', error);
        showToast(error.message, 'error');
        throw error;
    }
}

// Load all students
async function loadStudents() {
    try {
        const response = await apiRequest('/students');
        students = response.data;
        updateUI();
    } catch (error) {
        console.error('Error loading students:', error);
    }
}

// Handle form submission
async function handleSubmit() {
    const formData = {
        id: document.getElementById('studentId').value.trim(),
        name: document.getElementById('studentName').value.trim(),
        age: document.getElementById('studentAge').value || null,
        grade: document.getElementById('studentGrade').value.trim(),
        email: document.getElementById('studentEmail').value.trim(),
        phone: document.getElementById('studentPhone').value.trim(),
        address: document.getElementById('studentAddress').value.trim()
    };

    // Validation
    if (!formData.id || !formData.name) {
        showToast('Please fill in Student ID and Name', 'error');
        return;
    }

    try {
        if (editingId) {
            // Update existing student
            await apiRequest(`/students/${editingId}`, 'PUT', formData);
            showToast('Student updated successfully', 'success');
            editingId = null;
        } else {
            // Add new student
            await apiRequest('/students', 'POST', formData);
            showToast('Student added successfully', 'success');
        }

        resetForm();
        loadStudents();
    } catch (error) {
        // Error already shown in apiRequest
    }
}

// Edit student
function editStudent(student) {
    editingId = student.id;

    // Populate form
    document.getElementById('studentId').value = student.id;
    document.getElementById('studentName').value = student.name;
    document.getElementById('studentAge').value = student.age || '';
    document.getElementById('studentGrade').value = student.grade || '';
    document.getElementById('studentEmail').value = student.email || '';
    document.getElementById('studentPhone').value = student.phone || '';
    document.getElementById('studentAddress').value = student.address || '';

    // Update UI
    document.getElementById('formTitle').textContent = 'Edit Student';
    document.getElementById('formSubtitle').textContent = 'Update student information';
    document.getElementById('submitBtn').textContent = 'Update Student';
    document.getElementById('studentId').disabled = true;

    // Scroll to form
    window.scrollTo({ top: 0, behavior: 'smooth' });
}

// Delete student
async function deleteStudent(id) {
    if (!confirm('Are you sure you want to delete this student?')) {
        return;
    }

    try {
        await apiRequest(`/students/${id}`, 'DELETE');
        showToast('Student deleted successfully', 'success');
        loadStudents();
    } catch (error) {
        // Error already shown in apiRequest
    }
}

// Reset form
function resetForm() {
    document.getElementById('studentId').value = '';
    document.getElementById('studentName').value = '';
    document.getElementById('studentAge').value = '';
    document.getElementById('studentGrade').value = '';
    document.getElementById('studentEmail').value = '';
    document.getElementById('studentPhone').value = '';
    document.getElementById('studentAddress').value = '';

    editingId = null;
    document.getElementById('formTitle').textContent = 'Add New Student';
    document.getElementById('formSubtitle').textContent = 'Enter student details to add to the system';
    document.getElementById('submitBtn').textContent = 'Add Student';
    document.getElementById('studentId').disabled = false;
}

// Handle search
function handleSearch() {
    const searchTerm = document.getElementById('searchInput').value.toLowerCase();
    const filtered = students.filter(s =>
        s.name.toLowerCase().includes(searchTerm) ||
        s.id.toLowerCase().includes(searchTerm) ||
        (s.grade && s.grade.toLowerCase().includes(searchTerm))
    );
    renderStudentList(filtered);
}

// Toggle database view
function toggleDatabase() {
    const content = document.getElementById('databaseContent');
    const chevron = document.getElementById('dbChevron');
    
    if (content.style.display === 'none') {
        content.style.display = 'block';
        chevron.setAttribute('data-lucide', 'chevron-up');
    } else {
        content.style.display = 'none';
        chevron.setAttribute('data-lucide', 'chevron-down');
    }
    
    lucide.createIcons();
}

// Update UI
function updateUI() {
    // Update student count
    document.getElementById('studentCount').textContent = `${students.length} Total`;

    // Render student list
    renderStudentList(students);

    // Render table
    renderTable();
}

// Render student list
function renderStudentList(studentArray) {
    const listContainer = document.getElementById('studentList');

    if (studentArray.length === 0) {
        listContainer.innerHTML = `
            <div class="empty-state">
                <i data-lucide="user-plus" class="empty-icon"></i>
                <p>No students found</p>
                <p class="empty-subtitle">Add your first student to get started</p>
            </div>
        `;
        lucide.createIcons();
        return;
    }

    listContainer.innerHTML = studentArray.map(student => `
        <div class="student-card">
            <div class="student-card-header">
                <div>
                    <h3>${student.name}</h3>
                    <p class="student-id">ID: ${student.id}</p>
                </div>
                <div class="student-actions">
                    <button class="icon-btn edit" onclick='editStudent(${JSON.stringify(student)})' title="Edit">
                        <i data-lucide="edit-2" style="width: 18px; height: 18px;"></i>
                    </button>
                    <button class="icon-btn delete" onclick="deleteStudent('${student.id}')" title="Delete">
                        <i data-lucide="trash-2" style="width: 18px; height: 18px;"></i>
                    </button>
                </div>
            </div>
            <div class="student-details">
                ${student.grade ? `
                    <div>
                        <span class="detail-label">Grade:</span>
                        <span class="detail-value">${student.grade}</span>
                    </div>
                ` : ''}
                ${student.age ? `
                    <div>
                        <span class="detail-label">Age:</span>
                        <span class="detail-value">${student.age}</span>
                    </div>
                ` : ''}
                ${student.email ? `
                    <div style="grid-column: span 2;">
                        <span class="detail-label">Email:</span>
                        <span class="detail-value" style="font-size: 0.75rem;">${student.email}</span>
                    </div>
                ` : ''}
                ${student.phone ? `
                    <div style="grid-column: span 2;">
                        <span class="detail-label">Phone:</span>
                        <span class="detail-value">${student.phone}</span>
                    </div>
                ` : ''}
            </div>
        </div>
    `).join('');

    lucide.createIcons();
}

// Render table
function renderTable() {
    const tbody = document.getElementById('tableBody');

    if (students.length === 0) {
        tbody.innerHTML = `
            <tr>
                <td colspan="7" class="empty-table">No students in database</td>
            </tr>
        `;
        return;
    }

    tbody.innerHTML = students.map((student, idx) => `
        <tr>
            <td>${student.id}</td>
            <td style="font-weight: 500;">${student.name}</td>
            <td>${student.age || '-'}</td>
            <td>${student.grade || '-'}</td>
            <td style="font-size: 0.875rem;">${student.email || '-'}</td>
            <td>${student.phone || '-'}</td>
            <td>
                <div style="display: flex; gap: 0.5rem;">
                    <button class="icon-btn edit" onclick='editStudent(${JSON.stringify(student)})'>
                        <i data-lucide="edit-2" style="width: 16px; height: 16px;"></i>
                    </button>
                    <button class="icon-btn delete" onclick="deleteStudent('${student.id}')">
                        <i data-lucide="trash-2" style="width: 16px; height: 16px;"></i>
                    </button>
                </div>
            </td>
        </tr>
    `).join('');

    lucide.createIcons();
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    toast.textContent = message;
    toast.className = `toast ${type} show`;

    setTimeout(() => {
        toast.className = 'toast';
    }, 3000);
}