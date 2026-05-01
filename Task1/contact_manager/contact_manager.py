from contact import Contact
from utils import validate_email, validate_phone, validate_required, format_contacts_table
from file_handler import FileHandler

class ContactManager:
    """Main contact management system"""
    
    def __init__(self, data_file='contacts.json'):
        self.data_file = data_file
        self.contacts = []
        self.load_contacts()
    
    def load_contacts(self):
        """Load contacts from file"""
        self.contacts = FileHandler.load_from_json(self.data_file)
        print(f"Loaded {len(self.contacts)} contacts.")
    
    def save_contacts(self):
        """Save contacts to file"""
        success = FileHandler.save_to_json(self.contacts, self.data_file)
        if success:
            print("Contacts saved successfully.")
        return success
    
    def add_contact(self):
        """Add a new contact"""
        print("\n=== Add New Contact ===")
        try:
            full_name = validate_required(input("Full Name: "), "Full Name")
            phone = validate_required(input("Phone Number: "), "Phone Number")
            if not validate_phone(phone):
                raise ValueError("Invalid phone number format")
            
            email = validate_required(input("Email Address: "), "Email Address")
            if not validate_email(email):
                raise ValueError("Invalid email format")
            
            city = validate_required(input("City: "), "City")
            company = validate_required(input("Company: "), "Company")
            
            contact = Contact(full_name, phone, email, city, company)
            self.contacts.append(contact)
            self.save_contacts()
            
            print(f"\nContact '{full_name}' added successfully! ID: {contact.id}")
            return contact
            
        except ValueError as e:
            print(f"Error: {e}")
            return None
        except Exception as e:
            print(f"Unexpected error: {e}")
            return None
    
    def view_contacts(self):
        """View all contacts with pagination"""
        if not self.contacts:
            print("\nNo contacts to display.")
            return
        
        page = 1
        per_page = 10
        
        while True:
            print("\n" + format_contacts_table(self.contacts, page, per_page))
            
            total_pages = (len(self.contacts) + per_page - 1) // per_page
            print("\nOptions: [N]ext page, [P]revious page, [Q]uit to main menu")
            choice = input("Enter choice: ").lower()
            
            if choice == 'n' and page < total_pages:
                page += 1
            elif choice == 'p' and page > 1:
                page -= 1
            elif choice == 'q':
                break
            else:
                print("Invalid choice or boundary reached.")
    
    def search_contacts(self):
        """Search contacts by name, phone, or email"""
        print("\n=== Search Contacts ===")
        print("1. Search by Name")
        print("2. Search by Phone")
        print("3. Search by Email")
        
        choice = input("Select search type (1-3): ")
        query = input("Enter search term: ").lower()
        
        results = []
        if choice == '1':
            results = [c for c in self.contacts if query in c.full_name.lower()]
        elif choice == '2':
            results = [c for c in self.contacts if query in c.phone]
        elif choice == '3':
            results = [c for c in self.contacts if query in c.email.lower()]
        else:
            print("Invalid choice.")
            return
        
        if results:
            print(f"\nFound {len(results)} contact(s):")
            print(format_contacts_table(results))
        else:
            print("No contacts found matching your search.")
    
    def filter_contacts(self):
        """Filter contacts by city or company"""
        print("\n=== Filter Contacts ===")
        print("1. Filter by City")
        print("2. Filter by Company")
        
        choice = input("Select filter type (1-2): ")
        filter_value = input("Enter filter value: ").lower()
        
        results = []
        if choice == '1':
            results = [c for c in self.contacts if filter_value in c.city.lower()]
        elif choice == '2':
            results = [c for c in self.contacts if filter_value in c.company.lower()]
        else:
            print("Invalid choice.")
            return
        
        if results:
            print(f"\nFound {len(results)} contact(s):")
            print(format_contacts_table(results))
        else:
            print("No contacts found matching your filter.")
    
    def update_contact(self):
        """Update an existing contact"""
        print("\n=== Update Contact ===")
        contact_id = input("Enter contact ID to update: ")
        
        contact = self.find_contact_by_id(contact_id)
        if not contact:
            print("Contact not found.")
            return
        
        print(f"\nCurrent details for {contact.full_name}:")
        print(f"1. Full Name: {contact.full_name}")
        print(f"2. Phone: {contact.phone}")
        print(f"3. Email: {contact.email}")
        print(f"4. City: {contact.city}")
        print(f"5. Company: {contact.company}")
        print("6. Cancel")
        
        try:
            field = input("\nSelect field to update (1-5): ")
            
            if field == '1':
                contact.full_name = validate_required(input("New Full Name: "), "Full Name")
            elif field == '2':
                new_phone = validate_required(input("New Phone: "), "Phone")
                if not validate_phone(new_phone):
                    raise ValueError("Invalid phone format")
                contact.phone = new_phone
            elif field == '3':
                new_email = validate_required(input("New Email: "), "Email")
                if not validate_email(new_email):
                    raise ValueError("Invalid email format")
                contact.email = new_email
            elif field == '4':
                contact.city = validate_required(input("New City: "), "City")
            elif field == '5':
                contact.company = validate_required(input("New Company: "), "Company")
            elif field == '6':
                return
            else:
                print("Invalid field selection.")
                return
            
            from datetime import datetime
            contact.updated_at = datetime.now().isoformat()
            self.save_contacts()
            print(f"Contact '{contact.full_name}' updated successfully!")
            
        except ValueError as e:
            print(f"Error: {e}")
    
    def delete_contact(self):
        """Delete a contact"""
        print("\n=== Delete Contact ===")
        print("1. Delete by ID")
        print("2. Delete by Name")
        
        choice = input("Select option (1-2): ")
        
        if choice == '1':
            contact_id = input("Enter contact ID: ")
            contact = self.find_contact_by_id(contact_id)
        elif choice == '2':
            name = input("Enter full name: ").lower()
            matching = [c for c in self.contacts if c.full_name.lower() == name]
            if not matching:
                print("Contact not found.")
                return
            elif len(matching) > 1:
                print("Multiple contacts found with that name:")
                for c in matching:
                    print(f"ID: {c.id}, Name: {c.full_name}, Phone: {c.phone}")
                contact_id = input("Enter specific contact ID to delete: ")
                contact = self.find_contact_by_id(contact_id)
            else:
                contact = matching[0]
        else:
            print("Invalid choice.")
            return
        
        if contact:
            confirm = input(f"Are you sure you want to delete {contact.full_name}? (y/n): ")
            if confirm.lower() == 'y':
                self.contacts.remove(contact)
                self.save_contacts()
                print(f"Contact '{contact.full_name}' deleted successfully!")
        else:
            print("Contact not found.")
    
    def toggle_favorite(self):
        """Toggle favorite status for a contact"""
        contact_id = input("Enter contact ID: ")
        contact = self.find_contact_by_id(contact_id)
        
        if contact:
            contact.is_favorite = not contact.is_favorite
            status = "starred" if contact.is_favorite else "unstarred"
            self.save_contacts()
            print(f"Contact '{contact.full_name}' {status} successfully!")
        else:
            print("Contact not found.")
    
    def sort_contacts(self):
        """Sort contacts by different criteria"""
        print("\n=== Sort Contacts ===")
        print("1. Sort by Name (A-Z)")
        print("2. Sort by Name (Z-A)")
        print("3. Sort by Recently Added")
        print("4. Sort by Oldest Added")
        
        choice = input("Select sort option (1-4): ")
        
        if choice == '1':
            self.contacts.sort(key=lambda x: x.full_name.lower())
        elif choice == '2':
            self.contacts.sort(key=lambda x: x.full_name.lower(), reverse=True)
        elif choice == '3':
            self.contacts.sort(key=lambda x: x.created_at, reverse=True)
        elif choice == '4':
            self.contacts.sort(key=lambda x: x.created_at)
        else:
            print("Invalid choice.")
            return
        
        print("Contacts sorted successfully!")
        self.view_contacts()
    
    def export_contacts(self):
        """Export contacts to CSV"""
        filename = input("Enter export filename (default: contacts_export.csv): ") or "contacts_export.csv"
        if not filename.endswith('.csv'):
            filename += '.csv'
        
        success = FileHandler.export_to_csv(self.contacts, filename)
        if success:
            print(f"Contacts exported to {filename}")
        else:
            print("Export failed.")
    
    def import_contacts(self):
        """Import contacts from CSV"""
        filename = input("Enter import filename (CSV): ")
        imported = FileHandler.import_from_csv(filename)
        
        if imported:
            self.contacts.extend(imported)
            self.save_contacts()
            print(f"Imported {len(imported)} contacts from {filename}")
        else:
            print("Import failed or file not found.")
    
    def find_contact_by_id(self, contact_id):
        """Find contact by ID"""
        for contact in self.contacts:
            if contact.id == contact_id:
                return contact
        return None
