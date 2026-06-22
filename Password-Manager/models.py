from dataclasses import dataclass, field
from datetime import datetime
from typing import Optional


@dataclass
class PasswordEntry:
    """Model representing a single password entry"""
    id: Optional[int] = None
    website: str = ""
    username: str = ""
    encrypted_password: str = ""  # Stores the encrypted string
    category: str = ""
    created_at: str = field(default_factory=lambda: datetime.now().strftime("%Y-%m-%d %H:%M:%S"))

    def __str__(self):
        return f"Website: {self.website} | User: {self.username} | Cat: {self.category}"