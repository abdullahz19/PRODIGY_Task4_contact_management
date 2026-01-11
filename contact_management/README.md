# Contact Management System

A simple command-line based contact management application that allows users to store, manage, and organize contact information with persistent file storage.

## Features

✓ **Add Contact** - Add new contacts with name, phone number, and email address
✓ **View Contacts** - Display all stored contacts in a formatted list
✓ **Search Contact** - Find specific contacts by name
✓ **Edit Contact** - Update existing contact information
✓ **Delete Contact** - Remove contacts with confirmation
✓ **Persistent Storage** - Contacts are saved to a JSON file for data persistence
✓ **Input Validation** - Email and phone number format validation

## Project Structure

```
contact_management/
├── main.py                 # Main application entry point
├── contact_manager.py      # Contact storage and operations manager
├── contact.py              # Contact data model class
├── contacts.json          # Data file (auto-created on first use)
└── README.md              # This file
```

## File Descriptions

### contact.py
- **Contact Class**: Represents individual contact data
- Methods:
  - `to_dict()`: Convert contact to dictionary for JSON storage
  - `from_dict()`: Create contact from dictionary
  - `update()`: Modify contact information

### contact_manager.py
- **ContactManager Class**: Handles all contact operations and file persistence
- Key Methods:
  - `load_contacts()`: Load contacts from JSON file
  - `save_contacts()`: Save contacts to JSON file
  - `add_contact()`: Add new contact
  - `view_contacts()`: Display all contacts
  - `search_contact()`: Find contact by name
  - `edit_contact()`: Update contact information
  - `delete_contact()`: Remove contact with confirmation

### main.py
- **ContactApp Class**: Main application with user interface
- Methods:
  - `validate_email()`: Validate email format
  - `validate_phone()`: Validate phone number format
  - `run()`: Main application loop with menu

## Usage

### Running the Application

```bash
python main.py
```

### Menu Options

1. **Add New Contact** - Enter contact details (name, phone, email)
2. **View All Contacts** - Display all stored contacts
3. **Search Contact** - Find a contact by name
4. **Edit Contact** - Modify existing contact information
5. **Delete Contact** - Remove a contact from the system
6. **Exit** - Close the application

## Input Validation

- **Email**: Standard email format validation (e.g., user@example.com)
- **Phone**: Supports various formats with digits, spaces, hyphens, parentheses, and + sign
- **Name**: Non-empty string required
- **All fields**: Trimmed of leading/trailing whitespace

## Data Storage

- Contacts are stored in `contacts.json` file in JSON format
- Data is automatically saved after each operation (add, edit, delete)
- File is created automatically on first run if it doesn't exist
- Human-readable JSON format with 2-space indentation

## Example Contact Entry

```json
{
  "name": "John Doe",
  "phone": "+1 (555) 123-4567",
  "email": "john.doe@example.com"
}
```

## Features Implemented

✓ **Add Contacts** - Full validation for name, phone, and email
✓ **Persistent Storage** - JSON-based file storage for data persistence
✓ **View Contacts** - Formatted display of all contacts
✓ **Search Functionality** - Case-insensitive search by name
✓ **Edit Contacts** - Modify contact information with optional field updates
✓ **Delete Contacts** - Remove contacts with confirmation prompt
✓ **User-Friendly Interface** - Clear menu system with visual feedback
✓ **Error Handling** - Graceful handling of file I/O and user input errors

## Requirements

- Python 3.6 or higher
- No external dependencies required

## Notes

- Contact names must be unique
- All phone numbers and emails are stored as-is (no formatting applied)
- Email and phone validation is performed on input
- Deleted contacts cannot be recovered (confirmation required)
- All contact data is case-sensitive except for name searches (which are case-insensitive)
