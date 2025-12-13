import re
import hashlib

def validate_email(email):
    """Validate email format using regex pattern."""
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email) is not None

def validate_phone(phone):
    """Validate phone number format using regex pattern."""
    pattern = r'^\+?1?\d{9,15}$'
    return re.match(pattern, phone) is not None

def validate_age(age):
    """Validate age is a reasonable number between 1-150."""
    try:
        age_num = int(age)
        return 0 < age_num < 150
    except ValueError:
        return False

def validate_password(password):
    """Validate password meets security requirements.
    
    Requirements:
    - At least 8 characters
    - At least 1 uppercase letter
    - At least 1 lowercase letter  
    - At least 1 number
    """
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"
    if not any(c.isupper() for c in password):
        return False, "Password must contain at least one uppercase letter"
    if not any(c.islower() for c in password):
        return False, "Password must contain at least one lowercase letter"
    if not any(c.isdigit() for c in password):
        return False, "Password must contain at least one number"
    return True, ""

def hash_password(password):
    """Securely hash a password using SHA-256.
    
    Args:
        password: Plain text password to hash
        
    Returns:
        str: Hex digest of hashed password
    """
    return hashlib.sha256(password.encode()).hexdigest()