from password_manager import PasswordManager


def display_menu():
    """Display the main application menu"""
    print("\n" + "="*50)
    print("   🔐 Secure Password Manager 🔐")
    print("="*50)
    print("   1. Add Password")
    print("   2. View All Passwords")
    print("   3. Search Password")
    print("   4. Delete Password")
    print("   5. Exit")
    print("="*50)


def main():
    """Main entry point for the application"""
    manager = PasswordManager()
    
    print("\n🎉 Welcome to Secure Password Manager!")
    print("   Your passwords are encrypted and safe.")
    
    try:
        while True:
            display_menu()
            choice = input("\nSelect an option (1-5): ").strip()
            
            if choice == '1':
                manager.add_password()
            elif choice == '2':
                manager.view_passwords()
            elif choice == '3':
                manager.search_password()
            elif choice == '4':
                manager.delete_password()
            elif choice == '5':
                print("\n👋 Stay secure! Goodbye.\n")
                break
            else:
                print("\n❌ Invalid option. Please try again.")
                
    except KeyboardInterrupt:
        print("\n\n👋 Program interrupted. Goodbye!\n")
    finally:
        manager.close()


if __name__ == "__main__":
    main()