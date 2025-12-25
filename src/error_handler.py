class DataValidator:
    @staticmethod
    def validate_email(email):
        """Validate email format"""
        if not isinstance(email, str):
            raise TypeError("Email must be a string")
        if "@" not in email:
            raise ValueError("Email must contain '@'")
        if "." not in email.split("@")[-1]:
            raise ValueError("Email must have a domain extension")
        return email.lower()

    @staticmethod
    def validate_age(age):
        """Validate age (must be between 18 and 120)"""
        if not isinstance(age, (int, str)):
            raise TypeError("Age must be an integer or numeric string")
        
        try:
            age = int(age)
        except ValueError:
            raise ValueError("Age must be a valid number")
        
        if age < 18:
            raise ValueError("Age must be at least 18")
        if age > 120:
            raise ValueError("Age must be 120 or less")
        
        return age

    @staticmethod
    def validate_salary(salary):
        """Validate salary (must be positive number)"""
        if not isinstance(salary, (int, float, str)):
            raise TypeError("Salary must be a number")
        
        try:
            salary = float(salary)
        except ValueError:
            raise ValueError("Salary must be a valid number")
        
        if salary < 0:
            raise ValueError("Salary cannot be negative")
        if salary > 1000000:
            raise ValueError("Salary cannot exceed 1,000,000")
        
        return round(salary, 2)

class UserRegistration:
    def __init__(self):
        self.validator = DataValidator()
        self.registered_users = []
    
    def register_user(self, email, age, salary):
        """Register a new user with validation"""
        try:
            validated_email = self.validator.validate_email(email)
            validated_age = self.validator.validate_age(age)
            validated_salary = self.validator.validate_salary(salary)
            
            user_data = {
                'email': validated_email,
                'age': validated_age,
                'salary': validated_salary,
                'status': 'active'
            }
            
            self.registered_users.append(user_data)
            return {"success": True, "user": user_data, "message": "User registered successfully"}
            
        except (ValueError, TypeError) as e:
            return {"success": False, "error": str(e), "message": "Registration failed"}
    
    def get_user_count(self):
        return len(self.registered_users)