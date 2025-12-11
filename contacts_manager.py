# Contact Management System
# Week 3 Project - Functions & Dictionaries
# Author: Pawan Kumar

import json
import re
from datetime import datetime
import csv
import os

DATA_FILE = "contacts_data.json"

# -------------------- VALIDATION FUNCTIONS --------------------

def validate_phone(phone):
    """Validate phone number format (10-15 digits allowed)"""
    digits = re.sub(r'\D', '', phone)
    if 10 <= len(digits) <= 15:
        return True, digits
    return False, None

def validate_email(email):
    """Validate email format"""
    if email == "":
        return True
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

# -------------------- FILE OPERATIONS --------------------

def load_contacts():
    """Load contacts from JSON file"""
    if not os.path.exists(DATA_FILE):
        print("✅ No existing contacts file found. Starting fresh.")
        return {}

    try:
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        print("⚠ Error reading file. Starting fresh.")
        return {}

def save_contacts(contacts):
    """Save contacts dictionary to JSON file"""
    with open(DATA_FILE, "w") as f:
        json.dump(contacts, f, indent=4)
    print("✅ Contacts saved successfully!")

# -------------------- CRUD FUNCTIONS --------------------

def add_contact(contacts):
    print("\n--- ADD NEW CONTACT ---")

    # Name
    while True:
        name = input("Enter contact name: ").strip()
        if name:
            break
        print("Name cannot be empty!")

    # Phone
    while True:
        phone = input("Enter phone number: ").strip()
        valid, cleaned = validate_phone(phone)
        if valid:
            break
        print("Invalid phone number! Enter 10-15 digits.")

    # Email
    while True:
        email = input("Enter email (optional): ").strip()
        if validate_email(email):
            break
        print("Invalid email format!")

    address = input("Enter address (optional): ").strip()
    group = input("Enter group (Friends/Work/Family/Other): ").strip() or "Other"

    contacts[name] = {
        "phone": cleaned,
        "email": email or None,
        "address": address or None,
        "group": group,
        "created_at": datetime.now().isoformat(),
        "updated_at": datetime.now().isoformat()
    }

    save_contacts(contacts)
    print(f"✅ Contact '{name}' added successfully!")

def search_contact(contacts):
    term = input("\nEnter name to search: ").lower()
    results = {name: info for name, info in contacts.items() if term in name.lower()}

    if not results:
        print("No contacts found.")
        return

    print(f"\nFound {len(results)} contact(s):")
    print("-" * 50)
    for name, info in results.items():
        print(f"👤 {name}")
        print(f"   📞 Phone   : {info['phone']}")
        print(f"   📧 Email   : {info.get('email')}")
        print(f"   📍 Address : {info.get('address')}")
        print(f"   👥 Group   : {info['group']}")
        print()

def update_contact(contacts):
    name = input("\nEnter name to update: ").strip()
    if name not in contacts:
        print("Contact not found!")
        return

    print("\nLeave field empty to keep old value.\n")

    old = contacts[name]

    phone = input(f"New phone ({old['phone']}): ").strip()
    if phone:
        valid, cleaned = validate_phone(phone)
        if valid:
            old["phone"] = cleaned

    email = input(f"New email ({old.get('email')}): ").strip()
    if email:
        if validate_email(email):
            old["email"] = email

    address = input(f"New address ({old.get('address')}): ").strip()
    if address:
        old["address"] = address

    group = input(f"New group ({old['group']}): ").strip()
    if group:
        old["group"] = group

    old["updated_at"] = datetime.now().isoformat()

    save_contacts(contacts)
    print(f"✅ Contact '{name}' updated!")

def delete_contact(contacts):
    name = input("\nEnter name to delete: ").strip()
    if name not in contacts:
        print("Contact not found!")
        return
    
    confirm = input(f"Are you sure you want to delete '{name}'? (y/n): ").lower()
    if confirm == "y":
        del contacts[name]
        save_contacts(contacts)
        print(f"🗑️ Contact '{name}' deleted!")
    else:
        print("Delete cancelled.")

def display_all(contacts):
    if not contacts:
        print("\nNo contacts available.")
        return

    print(f"\n--- ALL CONTACTS ({len(contacts)} total) ---")
    print("=" * 60)

    for name, info in contacts.items():
        print(f"👤 {name}")
        print(f"   📞 {info['phone']}")
        if info["email"]:
            print(f"   📧 {info['email']}")
        if info["address"]:
            print(f"   📍 {info['address']}")
        print(f"   👥 {info['group']}")
        print("-" * 40)

# -------------------- STATISTICS --------------------

def show_statistics(contacts):
    print("\n--- CONTACT STATISTICS ---")
    
    total = len(contacts)
    print(f"Total Contacts: {total}")

    groups = {}
    for info in contacts.values():
        grp = info["group"]
        groups[grp] = groups.get(grp, 0) + 1

    print("\nContacts by Group:")
    for g, count in groups.items():
        print(f"  {g}: {count}")

# -------------------- MAIN MENU --------------------

def main():
    contacts = load_contacts()

    while True:
        print("\n==============================")
        print("     CONTACT MANAGEMENT")
        print("==============================")
        print("1. Add Contact")
        print("2. Search Contact")
        print("3. Update Contact")
        print("4. Delete Contact")
        print("5. View All Contacts")
        print("6. View Statistics")
        print("7. Exit")
        print("==============================")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_contact(contacts)
        elif choice == "2":
            search_contact(contacts)
        elif choice == "3":
            update_contact(contacts)
        elif choice == "4":
            delete_contact(contacts)
        elif choice == "5":
            display_all(contacts)
        elif choice == "6":
            show_statistics(contacts)
        elif choice == "7":
            save_contacts(contacts)
            print("\nThank you for using Contact Manager!")
            break
        else:
            print("Invalid choice! Enter 1–7.")

if __name__ == "__main__":
    main()
