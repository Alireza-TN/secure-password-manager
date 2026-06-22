import random
import string


def generate_strong_password(length: int = 16) -> str:
    """Generate a strong random password with mixed characters"""
    if length < 8:
        length = 8
    
    characters = string.ascii_letters + string.digits + "!@#$%^&*()"
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_password_strength(password: str) -> str:
    """Check the strength of a given password"""
    score = 0
    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in "!@#$%^&*()" for c in password):
        score += 1
        
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def display_entries(entries: list, encryption_manager=None):
    """Display a list of password entries, optionally decrypting passwords"""
    if not entries:
        print("\n📭 No entries found.")
        return
    
    print("\n" + "="*80)
    print(f"{'ID':<5} {'Website':<20} {'Username':<15} {'Category':<15} {'Password':<20}")
    print("="*80)
    
    for entry in entries:
        # Decrypt password for display if manager is provided
        display_pass = entry.encrypted_password
        if encryption_manager:
            try:
                display_pass = encryption_manager.decrypt(entry.encrypted_password)
                # Mask password for security unless explicitly shown
                display_pass = "*" * len(display_pass) 
            except Exception:
                display_pass = "[Decryption Error]"
                
        print(f"{entry.id:<5} {entry.website:<20} {entry.username:<15} {entry.category:<15} {display_pass:<20}")
    
    print("="*80)