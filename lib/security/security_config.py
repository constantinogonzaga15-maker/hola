"""
Security configuration and rate limiting functionality.
"""
import os
import json
import time
from pathlib import Path
from typing import Dict, Optional
from datetime import datetime, timedelta

class RateLimiter:
    """Rate limiting implementation."""
    def __init__(self, max_attempts: int = 5, window_seconds: int = 300):
        self.max_attempts = max_attempts
        self.window_seconds = window_seconds
        self.attempts: Dict[str, list] = {}

    def is_rate_limited(self, key: str) -> bool:
        """Check if a key is rate limited."""
        now = time.time()
        
        # Clean up old attempts
        if key in self.attempts:
            self.attempts[key] = [
                t for t in self.attempts[key]
                if now - t < self.window_seconds
            ]
        
        # Check attempts count
        attempts = self.attempts.get(key, [])
        if len(attempts) >= self.max_attempts:
            return True
        
        # Record new attempt
        if key not in self.attempts:
            self.attempts[key] = []
        self.attempts[key].append(now)
        return False

    def get_retry_after(self, key: str) -> Optional[int]:
        """Get seconds until retry is allowed."""
        if key not in self.attempts or not self.attempts[key]:
            return None
        
        oldest_attempt = min(self.attempts[key])
        retry_after = oldest_attempt + self.window_seconds - time.time()
        return max(0, int(retry_after))

class SecurityConfig:
    """Security configuration management."""
    DEFAULT_CONFIG = {
        'admin': {
            'email': 'admin@example.com',
            'password': None  # Must be set on first run
        },
        'password_policy': {
            'min_length': 8,
            'require_upper': True,
            'require_lower': True,
            'require_digit': True,
            'require_special': True
        },
        'rate_limiting': {
            'max_login_attempts': 5,
            'login_window_seconds': 300,
            'max_password_reset_attempts': 3,
            'password_reset_window_seconds': 3600
        },
        'session': {
            'timeout_minutes': 30
        }
    }

    def __init__(self):
        self.config_path = Path('config/security.json')
        self.config = self.load_config()
        self.login_limiter = RateLimiter(
            self.config['rate_limiting']['max_login_attempts'],
            self.config['rate_limiting']['login_window_seconds']
        )
        self.reset_limiter = RateLimiter(
            self.config['rate_limiting']['max_password_reset_attempts'],
            self.config['rate_limiting']['password_reset_window_seconds']
        )

    def load_config(self) -> dict:
        """Load security configuration from file."""
        if not self.config_path.exists():
            # Create config directory if it doesn't exist
            self.config_path.parent.mkdir(parents=True, exist_ok=True)
            
            # Write default config
            with open(self.config_path, 'w') as f:
                json.dump(self.DEFAULT_CONFIG, f, indent=2)
            
            return self.DEFAULT_CONFIG

        with open(self.config_path) as f:
            return json.load(f)

    def save_config(self):
        """Save current configuration to file."""
        with open(self.config_path, 'w') as f:
            json.dump(self.config, f, indent=2)

    def validate_password(self, password: str) -> tuple[bool, str]:
        """Validate password against policy."""
        policy = self.config['password_policy']
        
        if len(password) < policy['min_length']:
            return False, f"Password must be at least {policy['min_length']} characters"
        
        if policy['require_upper'] and not any(c.isupper() for c in password):
            return False, "Password must contain at least one uppercase letter"
        
        if policy['require_lower'] and not any(c.islower() for c in password):
            return False, "Password must contain at least one lowercase letter"
        
        if policy['require_digit'] and not any(c.isdigit() for c in password):
            return False, "Password must contain at least one digit"
        
        if policy['require_special'] and not any(not c.isalnum() for c in password):
            return False, "Password must contain at least one special character"
        
        return True, "Password meets requirements"

    def check_login_rate_limit(self, email: str) -> tuple[bool, Optional[int]]:
        """Check if login attempts are rate limited."""
        if self.login_limiter.is_rate_limited(email):
            retry_after = self.login_limiter.get_retry_after(email)
            return True, retry_after
        return False, None

    def check_reset_rate_limit(self, email: str) -> tuple[bool, Optional[int]]:
        """Check if password reset attempts are rate limited."""
        if self.reset_limiter.is_rate_limited(email):
            retry_after = self.reset_limiter.get_retry_after(email)
            return True, retry_after
        return False, None

    def is_session_valid(self, session_start: float) -> bool:
        """Check if a session is still valid."""
        timeout = self.config['session']['timeout_minutes']
        session_age = (datetime.now() - datetime.fromtimestamp(session_start)).total_seconds() / 60
        return session_age < timeout