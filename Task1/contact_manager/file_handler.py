import json
import csv
import os
from contact import Contact

class FileHandler:
    """Handle file operations for saving and loading contacts"""
    
    @staticmethod
    def save_to_json(contacts, filename='contacts.json'):
        """Save contacts to JSON file"""
        try:
            contacts_data = [contact.to_dict() for contact in contacts]
            with open(filename, 'w') as file:
                json.dump(contacts_data, file, indent=2)
            return True
        except Exception as e:
            print(f"Error saving to JSON: {e}")
            return False
    
    @staticmethod
    def load_from_json(filename='contacts.json'):
        """Load contacts from JSON file"""
        contacts = []
        try:
            if os.path.exists(filename):
                with open(filename, 'r') as file:
                    data = json.load(file)
                    contacts = [Contact.from_dict(item) for item in data]
        except Exception as e:
            print(f"Error loading JSON file: {e}")
        return contacts
    
    @staticmethod
    def export_to_csv(contacts, filename='contacts_export.csv'):
        """Export contacts to CSV file"""
        try:
            with open(filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.DictWriter(file, fieldnames=[
                    'id', 'full_name', 'phone', 'email', 'city', 'company', 
                    'is_favorite', 'created_at', 'updated_at'
                ])
                writer.writeheader()
                for contact in contacts:
                    writer.writerow(contact.to_dict())
            return True
        except Exception as e:
            print(f"Error exporting to CSV: {e}")
            return False
    
    @staticmethod
    def import_from_csv(filename):
        """Import contacts from CSV file"""
        contacts = []
        try:
            if os.path.exists(filename):
                with open(filename, 'r', encoding='utf-8') as file:
                    reader = csv.DictReader(file)
                    for row in reader:
                        contacts.append(Contact.from_dict(row))
        except Exception as e:
            print(f"Error importing CSV file: {e}")
        return contacts
