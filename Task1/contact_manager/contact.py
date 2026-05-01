import uuid
from datetime import datetime

class Contact:
    """Contact class to represent a single contact entry"""
    
    def __init__(self, full_name, phone, email, city, company, contact_id=None, 
                 is_favorite=False, created_at=None):
        self.id = contact_id if contact_id else str(uuid.uuid4())[:8]
        self.full_name = full_name
        self.phone = phone
        self.email = email
        self.city = city
        self.company = company
        self.is_favorite = is_favorite
        self.created_at = created_at if created_at else datetime.now().isoformat()
        self.updated_at = datetime.now().isoformat()
    
    def to_dict(self):
        """Convert contact object to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'full_name': self.full_name,
            'phone': self.phone,
            'email': self.email,
            'city': self.city,
            'company': self.company,
            'is_favorite': self.is_favorite,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create Contact object from dictionary"""
        return cls(
            full_name=data['full_name'],
            phone=data['phone'],
            email=data['email'],
            city=data['city'],
            company=data['company'],
            contact_id=data.get('id'),
            is_favorite=data.get('is_favorite', False),
            created_at=data.get('created_at')
        )
    
    def __str__(self):
        return f"{self.full_name} - {self.phone} - {self.email}"
