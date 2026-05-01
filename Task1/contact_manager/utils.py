import re
from datetime import datetime

def validate_email(email):
    """Validate email format"""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format (supports common formats)"""
    cleaned = re.sub(r'[\s\-\(\)\.]+', '', phone)
    return cleaned.isdigit() and 7 <= len(cleaned) <= 15

def validate_required(value, field_name):
    """Validate that a required field is not empty"""
    if not value or not value.strip():
        raise ValueError(f"{field_name} cannot be empty")
    return value.strip()

def format_contacts_table(contacts, page=1, per_page=10):
    """Format contacts list into a table string with pagination"""
    if not contacts:
        return "No contacts found."
    
    start_idx = (page - 1) * per_page
    end_idx = start_idx + per_page
    page_contacts = contacts[start_idx:end_idx]
    
    header = f"{'ID':<10} {'Name':<25} {'Phone':<15} {'Email':<30} {'City':<15} {'Company':<20} {'*':<5}"
    separator = "-" * 125
    
    lines = [header, separator]
    
    for contact in page_contacts:
        favorite = "*" if contact.is_favorite else " "
        lines.append(
            f"{contact.id:<10} {contact.full_name[:24]:<25} {contact.phone[:14]:<15} "
            f"{contact.email[:29]:<30} {contact.city[:14]:<15} {contact.company[:19]:<20} {favorite:<5}"
        )
    
    total_pages = (len(contacts) + per_page - 1) // per_page
    lines.append(separator)
    lines.append(f"Page {page} of {total_pages} | Total contacts: {len(contacts)}")
    
    return "\n".join(lines)

def print_success(message):
    """Print success message"""
    print(f"[SUCCESS] {message}")

def print_error(message):
    """Print error message"""
    print(f"[ERROR] {message}")

def print_info(message):
    """Print info message"""
    print(f"[INFO] {message}")
