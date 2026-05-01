#!/usr/bin/env python3
"""
Advanced CLI Contact Management System
Hasnain Karimain Educational Academy
Software House & Training Center
"""

from cli import ContactManagerCLI

def main():
    """Main entry point of the application"""
    try:
        cli = ContactManagerCLI()
        cli.run()
    except Exception as e:
        print(f"Fatal error: {e}")
        return 1
    return 0

if __name__ == "__main__":
    exit(main())
