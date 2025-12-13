"""
Unit tests for login flow.
"""
import unittest
from unittest.mock import MagicMock, patch
from tkinter import Tk
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from lib.db import verify_user
import tkinter as tk
from lib.pages.auth_pages import show_login
import app_globals

class TestLoginFlow(unittest.TestCase):
    """Test cases for login functionality."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment."""
        TestLoginFlow.root = app_globals.root
        if not TestLoginFlow.root:
            TestLoginFlow.root = Tk()
            TestLoginFlow.root.withdraw()  # Hide window for headless testing
        
        # Mock the navigation module
        TestLoginFlow.nav_patcher = patch('lib.modern_navigation.get_nav')
        TestLoginFlow.mock_nav = TestLoginFlow.nav_patcher.start()
        TestLoginFlow.mock_nav.return_value = MagicMock()

    def setUp(self):
        """Set up each test."""
        # Mock database
        self.patcher = patch('lib.db.verify_user')
        self.mock_verify = self.patcher.start()
        
        # Reset root state
        if hasattr(TestLoginFlow.root, 'current_user'):
            delattr(TestLoginFlow.root, 'current_user')

    def tearDown(self):
        """Clean up after each test."""
        self.patcher.stop()

    def test_successful_login(self):
        """Test successful login flow."""
        # Set up mocks
        self.mock_verify.return_value = {
            'id': 1,
            'email': 'test@example.com',
            'name': 'Test User',
            'is_admin': False
        }
        
        # Mock widgets
        self.mock_input = MagicMock()
        self.mock_input.get.return_value = 'test@example.com'
        self.mock_password = MagicMock()
        self.mock_password.get.return_value = 'password123'
        
        with patch('lib.ui.widgets.ModernInput') as mock_modern_input:
            mock_modern_input.side_effect = [self.mock_input, self.mock_password]

        # Show login window
        login_window = show_login()

        # Simulate login
        login_window.nametowidget('email').insert(0, 'test@example.com')
        login_window.nametowidget('password').insert(0, 'password123')
        login_window.nametowidget('login_button').invoke()

        # Verify behavior
        self.mock_verify.assert_called_once_with('test@example.com', 'password123')
        self.assertTrue(hasattr(TestLoginFlow.root, 'current_user'))
        self.assertEqual(TestLoginFlow.root.current_user['email'], 'test@example.com')

    def test_failed_login(self):
        """Test failed login attempt."""
        # Set up mock
        self.mock_verify.return_value = None

        # Show login window
        login_window = show_login()

        # Simulate login
        login_window.nametowidget('email').insert(0, 'wrong@example.com')
        login_window.nametowidget('password').insert(0, 'wrongpass')
        login_window.nametowidget('login_button').invoke()

        # Verify behavior
        self.mock_verify.assert_called_once_with('wrong@example.com', 'wrongpass')
        self.assertFalse(hasattr(TestLoginFlow.root, 'current_user'))

    def test_empty_fields(self):
        """Test login attempt with empty fields."""
        # Show login window
        login_window = show_login()

        # Simulate login with empty fields
        login_window.nametowidget('login_button').invoke()

        # Verify behavior
        self.mock_verify.assert_not_called()
        self.assertFalse(hasattr(TestLoginFlow.root, 'current_user'))

if __name__ == '__main__':
    unittest.main()