import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from error_handler import UserRegistration

def main():
    print("=== User Registration System ===")
    registration = UserRegistration()
    
    while True:
        print("\n1. Register User")
        print("2. View Registered Users")
        print("3. Run Tests")
        print("4. Exit")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == "1":
            register_user_interactive(registration)
        elif choice == "2":
            view_users(registration)
        elif choice == "3":
            run_tests()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

def register_user_interactive(registration):
    print("\n--- Register New User ---")
    
    email = input("Enter email: ").strip()
    age = input("Enter age: ").strip()
    salary = input("Enter salary: ").strip()
    
    result = registration.register_user(email, age, salary)
    
    if result["success"]:
        print(f"✅ SUCCESS: {result['message']}")
        print(f"   User: {result['user']}")
    else:
        print(f"❌ FAILED: {result['message']}")
        print(f"   Error: {result['error']}")

def view_users(registration):
    print("\n--- Registered Users ---")
    if registration.get_user_count() == 0:
        print("No users registered yet.")
    else:
        for i, user in enumerate(registration.registered_users, 1):
            print(f"{i}. Email: {user['email']}, Age: {user['age']}, Salary: ${user['salary']:,.2f}")

def run_tests():
    print("\n--- Running Tests ---")
    import subprocess
    import sys
    subprocess.run([sys.executable, "-m", "unittest", "tests.test_error_handler"])

if __name__ == "__main__":
    main()