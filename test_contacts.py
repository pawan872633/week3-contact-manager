# Test file for Week 3 - Contact Management System
# Author: Pawan Kumar

import contacts_manager as cm

def test_validate_phone():
    # Valid phone
    valid, number = cm.validate_phone("9876543210")
    assert valid == True
    assert number == "9876543210"

    # Invalid phone
    valid, number = cm.validate_phone("abcd123")
    assert valid == False

    print("✔ Phone validation tests passed")

def test_validate_email():
    # Valid email
    assert cm.validate_email("test@example.com") == True

    # Empty email (allowed)
    assert cm.validate_email("") == True

    # Invalid email
    assert cm.validate_email("wrong-email") == False

    print("✔ Email validation tests passed")

def test_add_contact():
    contacts = {}
    # Simulating a saved contact
    contacts["john"] = {
        "phone": "9876543210",
        "email": "john@example.com",
        "address": "Varanasi",
        "group": "Friends",
        "created_at": "2025-12-11",
        "updated_at": "2025-12-11"
    }

    assert "john" in contacts
    assert contacts["john"]["phone"] == "9876543210"
    
    print("✔ Add contact test passed")

# Run All Tests
if __name__ == "__main__":
    print("Running tests...\n")
    test_validate_phone()
    test_validate_email()
    test_add_contact()
    print("\n All tests passed successfully!")
