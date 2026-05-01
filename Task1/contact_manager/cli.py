from contact_manager import ContactManager

class ContactManagerCLI:
    """Command-line interface for Contact Management System"""
    
    def __init__(self):
        self.manager = ContactManager()
    
    def display_menu(self):
        """Display the main menu"""
        print("\n" + "="*50)
        print("     CONTACT MANAGEMENT SYSTEM")
        print("="*50)
        print("1.  Add New Contact")
        print("2.  View All Contacts")
        print("3.  Search Contacts")
        print("4.  Filter Contacts")
        print("5.  Update Contact")
        print("6.  Delete Contact")
        print("7.  Toggle Favorite/Star")
        print("8.  Sort Contacts")
        print("9.  Export to CSV")
        print("10. Import from CSV")
        print("11. Exit")
        print("="*50)
    
    def run(self):
        """Main application loop"""
        print("\n" + "="*50)
        print("  WELCOME TO CONTACT MANAGEMENT SYSTEM")
        print("  Hasnain Karimain Educational Academy")
        print("="*50)
        
        while True:
            try:
                self.display_menu()
                choice = input("\nEnter your choice (1-11): ").strip()
                
                if choice == '1':
                    self.manager.add_contact()
                elif choice == '2':
                    self.manager.view_contacts()
                elif choice == '3':
                    self.manager.search_contacts()
                elif choice == '4':
                    self.manager.filter_contacts()
                elif choice == '5':
                    self.manager.update_contact()
                elif choice == '6':
                    self.manager.delete_contact()
                elif choice == '7':
                    self.manager.toggle_favorite()
                elif choice == '8':
                    self.manager.sort_contacts()
                elif choice == '9':
                    self.manager.export_contacts()
                elif choice == '10':
                    self.manager.import_contacts()
                elif choice == '11':
                    print("\nThank you for using Contact Management System!")
                    print("Goodbye!")
                    break
                else:
                    print("Invalid choice. Please try again.")
                
                input("\nPress Enter to continue...")
                
            except KeyboardInterrupt:
                print("\n\nProgram interrupted by user.")
                break
            except Exception as e:
                print(f"An unexpected error occurred: {e}")
                input("\nPress Enter to continue...")
