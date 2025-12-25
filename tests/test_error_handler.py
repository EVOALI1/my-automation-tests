import unittest
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'src'))

from error_handler import DataValidator, UserRegistration

class TestDataValidator(unittest.TestCase):
    def setUp(self):
        self.validator = DataValidator()
    
    # Email Validation Tests
    def test_valid_email(self):
        print("Test 1: Testing valid email...")
        result = self.validator.validate_email("test@example.com")
        self.assertEqual(result, "test@example.com")
        print("✓ PASS - Valid email accepted")
    
    def test_email_missing_at(self):
        print("Test 2: Testing email missing '@'...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_email("invalid-email.com")
        self.assertIn("must contain '@'", str(context.exception))
        print("✓ PASS - Missing '@' correctly detected")
    
    def test_email_missing_domain(self):
        print("Test 3: Testing email missing domain...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_email("test@domain")
        self.assertIn("domain extension", str(context.exception))
        print("✓ PASS - Missing domain correctly detected")
    
    def test_email_non_string(self):
        print("Test 4: Testing non-string email...")
        with self.assertRaises(TypeError) as context:
            self.validator.validate_email(123)
        self.assertIn("must be a string", str(context.exception))
        print("✓ PASS - Non-string email correctly rejected")
    
    # Age Validation Tests
    def test_valid_age(self):
        print("Test 5: Testing valid age...")
        result = self.validator.validate_age(25)
        self.assertEqual(result, 25)
        print("✓ PASS - Valid age accepted")
    
    def test_age_too_young(self):
        print("Test 6: Testing age too young...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_age(16)
        self.assertIn("at least 18", str(context.exception))
        print("✓ PASS - Underage correctly detected")
    
    def test_age_too_old(self):
        print("Test 7: Testing age too old...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_age(150)
        self.assertIn("120 or less", str(context.exception))
        print("✓ PASS - Overage correctly detected")
    
    def test_age_string_valid(self):
        print("Test 8: Testing age as valid string...")
        result = self.validator.validate_age("30")
        self.assertEqual(result, 30)
        print("✓ PASS - String age converted and accepted")
    
    def test_age_string_invalid(self):
        print("Test 9: Testing age as invalid string...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_age("thirty")
        self.assertIn("valid number", str(context.exception))
        print("✓ PASS - Invalid string age correctly rejected")
    
    # Salary Validation Tests
    def test_valid_salary(self):
        print("Test 10: Testing valid salary...")
        result = self.validator.validate_salary(50000.50)
        self.assertEqual(result, 50000.5)
        print("✓ PASS - Valid salary accepted")
    
    def test_negative_salary(self):
        print("Test 11: Testing negative salary...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_salary(-1000)
        self.assertIn("cannot be negative", str(context.exception))
        print("✓ PASS - Negative salary correctly rejected")
    
    def test_salary_too_high(self):
        print("Test 12: Testing salary too high...")
        with self.assertRaises(ValueError) as context:
            self.validator.validate_salary(2000000)
        self.assertIn("cannot exceed", str(context.exception))
        print("✓ PASS - Excessive salary correctly rejected")
    
    def test_salary_string_valid(self):
        print("Test 13: Testing salary as valid string...")
        result = self.validator.validate_salary("75000.75")
        self.assertEqual(result, 75000.75)
        print("✓ PASS - String salary converted and accepted")

class TestUserRegistration(unittest.TestCase):
    def setUp(self):
        self.registration = UserRegistration()
    
    def test_successful_registration(self):
        print("Test 14: Testing successful user registration...")
        result = self.registration.register_user("user@test.com", 25, 50000)
        self.assertTrue(result["success"])
        self.assertEqual(result["user"]["email"], "user@test.com")
        self.assertEqual(self.registration.get_user_count(), 1)
        print("✓ PASS - User registered successfully")
    
    def test_registration_invalid_email(self):
        print("Test 15: Testing registration with invalid email...")
        result = self.registration.register_user("invalid-email", 25, 50000)
        self.assertFalse(result["success"])
        self.assertIn("failed", result["message"])
        self.assertEqual(self.registration.get_user_count(), 0)
        print("✓ PASS - Invalid email registration correctly rejected")
    
    def test_registration_invalid_age(self):
        print("Test 16: Testing registration with invalid age...")
        result = self.registration.register_user("test@example.com", 15, 50000)
        self.assertFalse(result["success"])
        self.assertIn("failed", result["message"])
        print("✓ PASS - Invalid age registration correctly rejected")
    
    def test_multiple_valid_registrations(self):
        print("Test 17: Testing multiple valid registrations...")
        result1 = self.registration.register_user("user1@test.com", 25, 50000)
        result2 = self.registration.register_user("user2@test.com", 30, 60000)
        self.assertTrue(result1["success"])
        self.assertTrue(result2["success"])
        self.assertEqual(self.registration.get_user_count(), 2)
        print("✓ PASS - Multiple registrations successful")

if __name__ == '__main__':
    print("Starting Error Handling Test Suite...")
    print("=" * 50)
    unittest.main(verbosity=0)
    print("=" * 50)
    print("All tests completed!")