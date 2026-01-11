"""Contact storage manager for handling file persistence"""

import json
import os
from contact import Contact


class ContactManager:
    """Manages contact storage and operations with file persistence"""
    
    def __init__(self, filename='contacts.json'):
        """Initialize contact manager with specified storage file"""
        self.filename = filename
        self.contacts = []
        self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from JSON file"""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r', encoding='utf-8') as file:
                    data = json.load(file)
                    self.contacts = [Contact.from_dict(contact) for contact in data]
                    print(f"✓ Loaded {len(self.contacts)} contacts from file.\n")
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading contacts: {e}\n")
                self.contacts = []
        else:
            self.contacts = []
    
    def save_contacts(self):
        """Save contacts to JSON file"""
        try:
            with open(self.filename, 'w', encoding='utf-8') as file:
                data = [contact.to_dict() for contact in self.contacts]
                json.dump(data, file, indent=2, ensure_ascii=False)
                print("✓ Contacts saved successfully.\n")
        except IOError as e:
            print(f"Error saving contacts: {e}\n")
    
    def add_contact(self, name, phone, email):
        """Add a new contact"""
        if self._contact_exists(name):
            print(f"✗ Contact '{name}' already exists.\n")
            return False
        
        contact = Contact(name, phone, email)
        self.contacts.append(contact)
        self.save_contacts()
        print(f"✓ Contact '{name}' added successfully.\n")
        return True
    
    def view_contacts(self):
        """Display all contacts in a formatted list"""
        if not self.contacts:
            print("No contacts available.\n")
            return
        
        print("\n" + "=" * 70)
        print("CONTACT LIST")
        print("=" * 70)
        for index, contact in enumerate(self.contacts, 1):
            print(f"{index}. {contact}")
        print("=" * 70 + "\n")
    
    def search_contact(self, name):
        """Find a contact by name (case-insensitive)"""
        for contact in self.contacts:
            if contact.name.lower() == name.lower():
                return contact
        return None
    
    def _contact_exists(self, name):
        """Check if contact with given name exists"""
        return self.search_contact(name) is not None
    
    def edit_contact(self, name):
        """Edit an existing contact"""
        contact = self.search_contact(name)
        if not contact:
            print(f"✗ Contact '{name}' not found.\n")
            return False
        
        print(f"\nEditing contact: {contact}")
        print("Leave field empty to keep current value.\n")
        
        new_name = input(f"Enter new name [{contact.name}]: ").strip()
        new_phone = input(f"Enter new phone [{contact.phone}]: ").strip()
        new_email = input(f"Enter new email [{contact.email}]: ").strip()
        
        contact.update(
            name=new_name if new_name else None,
            phone=new_phone if new_phone else None,
            email=new_email if new_email else None
        )
        
        self.save_contacts()
        print(f"✓ Contact updated successfully.\n")
        return True
    
    def delete_contact(self, name):
        """Delete a contact by name"""
        contact = self.search_contact(name)
        if not contact:
            print(f"✗ Contact '{name}' not found.\n")
            return False
        
        confirm = input(f"Are you sure you want to delete '{contact.name}'? (yes/no): ").strip().lower()
        if confirm in ['yes', 'y']:
            self.contacts.remove(contact)
            self.save_contacts()
            print(f"✓ Contact '{name}' deleted successfully.\n")
            return True
        else:
            print("Deletion cancelled.\n")
            return False
    
    def get_contact_count(self):
        """Get total number of contacts"""
        return len(self.contacts)
