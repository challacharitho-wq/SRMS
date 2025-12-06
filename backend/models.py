class Student:
    """Student model class"""
    
    def __init__(self, id, name, age=None, grade=None, email=None, phone=None, address=None):
        """
        Initialize a Student object
        
        Args:
            id (str): Unique student ID
            name (str): Student name
            age (int, optional): Student age
            grade (str, optional): Student grade/class
            email (str, optional): Student email
            phone (str, optional): Student phone number
            address (str, optional): Student address
        """
        self.id = id
        self.name = name
        self.age = age
        self.grade = grade
        self.email = email
        self.phone = phone
        self.address = address
    
    def to_dict(self):
        """
        Convert Student object to dictionary
        
        Returns:
            dict: Dictionary representation of student
        """
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'grade': self.grade,
            'email': self.email,
            'phone': self.phone,
            'address': self.address
        }
    
    @staticmethod
    def from_dict(data):
        """
        Create Student object from dictionary
        
        Args:
            data (dict): Dictionary containing student data
            
        Returns:
            Student: Student object
        """
        return Student(
            id=data.get('id'),
            name=data.get('name'),
            age=data.get('age'),
            grade=data.get('grade'),
            email=data.get('email'),
            phone=data.get('phone'),
            address=data.get('address')
        )
    
    def validate(self):
        """
        Validate student data
        
        Returns:
            tuple: (bool, str) - (is_valid, error_message)
        """
        if not self.id or not self.id.strip():
            return False, "Student ID is required"
        
        if not self.name or not self.name.strip():
            return False, "Student name is required"
        
        if self.age is not None:
            try:
                age = int(self.age)
                if age < 1 or age > 100:
                    return False, "Age must be between 1 and 100"
            except (ValueError, TypeError):
                return False, "Age must be a valid number"
        
        if self.email and self.email.strip():
            if '@' not in self.email:
                return False, "Invalid email format"
        
        return True, ""
    
    def __str__(self):
        """String representation of Student"""
        return f"Student(ID: {self.id}, Name: {self.name}, Grade: {self.grade})"
    
    def __repr__(self):
        """Official string representation of Student"""
        return self.__str__()