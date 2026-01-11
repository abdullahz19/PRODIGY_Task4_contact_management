"""Main application for the Contact Management System"""

import re
from contact_manager import ContactManager


class ContactApp:
    """Main application class for the contact management system"""
    
    def __init__(self):
        """Initialize the application"""
        self.manager = ContactManager('contacts.json')
    
    def validate_email(self, email):
        """Validate email format"""
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None
    
    def validate_phone(self, phone):
        """Validate phone number format (basic validation)"""
        # Allow digits, spaces, hyphens, +, and parentheses
        phone_pattern = r'^[+]?[\d\s\-()]{7,}$'
        return re.match(phone_pattern, phone) is not None
    
    def add_contact(self):
        """Get contact info from user and add contact"""
        print("\n--- ADD NEW CONTACT ---")
        
        name = input("Enter contact name: ").strip()
        if not name:
            print("✗ Name cannot be empty.\n")
            return
        
        phone = input("Enter phone number: ").strip()
        if not phone:
            print("✗ Phone number cannot be empty.\n")
            return
        if not self.validate_phone(phone):
            print("✗ Invalid phone number format.\n")
            return
        
        email = input("Enter email address: ").strip()
        if not email:
            print("✗ Email cannot be empty.\n")
            return
        if not self.validate_email(email):
            print("✗ Invalid email format.\n")
            return
        
        self.manager.add_contact(name, phone, email)
    
    def view_contacts(self):
        """Display all contacts"""
        self.manager.view_contacts()
    
    def edit_contact(self):
        """Edit an existing contact"""
        print("\n--- EDIT CONTACT ---")
        name = input("Enter contact name to edit: ").strip()
        if not name:
            print("✗ Name cannot be empty.\n")
            return
        self.manager.edit_contact(name)
    
    def delete_contact(self):
        """Delete a contact"""
        print("\n--- DELETE CONTACT ---")
        name = input("Enter contact name to delete: ").strip()
        if not name:
            print("✗ Name cannot be empty.\n")
            return
        self.manager.delete_contact(name)
    
    def search_contact(self):
        """Search for a specific contact"""
        print("\n--- SEARCH CONTACT ---")
        name = input("Enter contact name to search: ").strip()
        if not name:
            print("✗ Name cannot be empty.\n")
            return
        
        contact = self.manager.search_contact(name)
        if contact:
            print(f"\nFound: {contact}\n")
        else:
            print(f"✗ Contact '{name}' not found.\n")
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "=" * 50)
        print("    CONTACT MANAGEMENT SYSTEM")
        print("=" * 50)
        print(f"Total Contacts: {self.manager.get_contact_count()}")
        print("-" * 50)
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Search Contact")
        print("4. Edit Contact")
        print("5. Delete Contact")
        print("6. Exit")
        print("=" * 50)
    
    def run(self):
        """Run the main application loop"""
        print("\n" + "=" * 50)
        print("Welcome to Contact Management System")
        print("=" * 50)
        
        while True:
            self.display_menu()
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                self.add_contact()
            elif choice == '2':
                self.view_contacts()
            elif choice == '3':
                self.search_contact()
            elif choice == '4':
                self.edit_contact()
            elif choice == '5':
                self.delete_contact()
            elif choice == '6':
                print("\nThank you for using Contact Management System. Goodbye!\n")
                break
            else:
                print("✗ Invalid choice. Please enter a number between 1 and 6.\n")


if __name__ == "__main__":
    app = ContactApp()
    app.run()
