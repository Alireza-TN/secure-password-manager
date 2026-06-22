from database import Database
from encryption import EncryptionManager
from models import PasswordEntry
from utils import generate_strong_password, check_password_strength, display_entries


class PasswordManager:
    """Main logic class for managing passwords securely"""
    
    VALID_CATEGORIES = ["Social", "Work", "Finance", "Gaming", "Other"]

    def __init__(self):
        self.db = Database()
        self.encryption = EncryptionManager()

    def add_password(self):
        """Add a new password entry with encryption"""
        print("\n🔐 Add New Password")
        print("-" * 40)
        
        website = input("Enter Website (e.g., github.com): ").strip()
        if not website:
            print("❌ Website cannot be empty.")
            return
            
        username = input("Enter Username/Email: ").strip()
        
        # Category selection
        print("\nAvailable categories:")
        for idx, cat in enumerate(self.VALID_CATEGORIES, 1):
            print(f"  {idx}. {cat}")
        
        while True:
            cat_input = input("Select category (number or name): ").strip()
            if cat_input.isdigit():
                idx = int(cat_input)
                if 1 <= idx <= len(self.VALID_CATEGORIES):
                    category = self.VALID_CATEGORIES[idx - 1]
                    break
            elif cat_input.capitalize() in self.VALID_CATEGORIES:
                category = cat_input.capitalize()
                break
            print("❌ Invalid category.")

        # Password handling
        use_generator = input("Generate strong password? (y/n): ").strip().lower()
        if use_generator == 'y':
            password = generate_strong_password()
            print(f"✅ Generated Password: {password}")
            print(f"   Strength: {check_password_strength(password)}")
        else:
            password = input("Enter Password: ").strip()
            print(f"   Strength: {check_password_strength(password)}")

        if not password:
            print("❌ Password cannot be empty.")
            return

        # Encrypt the password before saving
        encrypted_pass = self.encryption.encrypt(password)
        
        entry = PasswordEntry(
            website=website,
            username=username,
            encrypted_password=encrypted_pass,
            category=category
        )
        
        entry_id = self.db.add_entry(entry)
        print(f"\n✅ Password saved successfully! (ID: {entry_id})")

    def view_passwords(self):
        """View all stored passwords (masked)"""
        print("\n📂 All Saved Passwords")
        entries = self.db.get_all_entries()
        display_entries(entries, self.encryption)

    def search_password(self):
        """Search for a specific website"""
        print("\n🔍 Search Password")
        query = input("Enter website name to search: ").strip()
        if not query:
            return
            
        entries = self.db.search_by_website(query)
        if entries:
            print(f"\nFound {len(entries)} result(s):")
            # For search results, we might want to show the actual password after confirmation
            display_entries(entries, self.encryption)
            
            # Option to reveal password
            if entries:
                reveal = input("\nReveal actual passwords for these entries? (y/n): ").strip().lower()
                if reveal == 'y':
                    print("\n👀 Revealed Passwords:")
                    print("="*80)
                    for entry in entries:
                        try:
                            real_pass = self.encryption.decrypt(entry.encrypted_password)
                            print(f"Website: {entry.website} | User: {entry.username} | Pass: {real_pass}")
                        except Exception:
                            print(f"Website: {entry.website} | [Error Decrypting]")
                    print("="*80)
        else:
            print("📭 No entries found matching your search.")

    def delete_password(self):
        """Delete a password entry by ID"""
        print("\n🗑️ Delete Password")
        self.view_passwords()
        
        try:
            entry_id = int(input("\nEnter ID to delete: ").strip())
            if self.db.delete_entry(entry_id):
                print(f"✅ Entry with ID {entry_id} deleted.")
            else:
                print("❌ Entry not found.")
        except ValueError:
            print("❌ Invalid ID format.")

    def close(self):
        """Close resources"""
        self.db.close()