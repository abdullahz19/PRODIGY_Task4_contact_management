"""Contact class for storing individual contact information"""

class Contact:
    """Represents a single contact with name, phone, and email"""
    
    def __init__(self, name, phone, email):
        """Initialize a contact with name, phone number, and email"""
        self.name = name
        self.phone = phone
        self.email = email
    
    def to_dict(self):
        """Convert contact to dictionary for JSON serialization"""
        return {
            'name': self.name,
            'phone': self.phone,
            'email': self.email
        }
    
    @staticmethod
    def from_dict(data):
        """Create a contact from dictionary data"""
        return Contact(data['name'], data['phone'], data['email'])
    
    def __str__(self):
        """String representation of contact"""
        return f"Name: {self.name:<20} | Phone: {self.phone:<15} | Email: {self.email}"
    
    def update(self, name=None, phone=None, email=None):
        """Update contact information"""
        if name:
            self.name = name
        if phone:
            self.phone = phone
        if email:
            self.email = email
