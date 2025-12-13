"""
Tests for profile management functionality.
"""
import unittest
from unittest.mock import MagicMock, patch
import tkinter as tk
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from lib.pages.profile import show_profile
from lib.db import update_user_profile, set_user_password, verify_user
from lib.security.security_config import security_config

class TestProfileManagement(unittest.TestCase):
    """Test cases for profile management."""
    
    @classmethod
    def setUpClass(cls):
        """Set up test environment."""
        cls.root = tk.Tk()
        cls.root.withdraw()
        
        # Mock navigation
        cls.nav_patcher = patch('lib.modern_navigation.get_nav')
        cls.mock_nav = cls.nav_patcher.start()
        cls.mock_nav.return_value = MagicMock()
    
    @classmethod
    def tearDownClass(cls):
        """Clean up test environment."""
        cls.nav_patcher.stop()
        cls.root.destroy()
    
    def setUp(self):
        """Set up each test."""
        self.user_data = {
            'id': '123',
            'name': 'Test User',
            'email': 'test@example.com',
            'is_admin': False
        }
        
        # Mock database operations
        self.update_patcher = patch('lib.db.update_user_profile')
        self.mock_update = self.update_patcher.start()
        
        self.password_patcher = patch('lib.db.set_user_password')
        self.mock_set_password = self.password_patcher.start()
        
        self.verify_patcher = patch('lib.db.verify_user')
        self.mock_verify = self.verify_patcher.start()
    
    def tearDown(self):
        """Clean up after each test."""
        self.update_patcher.stop()
        self.password_patcher.stop()
        self.verify_patcher.stop()
    
    def test_update_profile(self):
        """Test basic profile information update."""
        # Show profile page
        profile_page = show_profile(self.user_data)
        
        # Update name and email
        name_input = profile_page.nametowidget('name_input')
        email_input = profile_page.nametowidget('email_input')
        
        name_input.delete(0, tk.END)
        name_input.insert(0, 'Updated Name')
        
        email_input.delete(0, tk.END)
        email_input.insert(0, 'updated@example.com')
        
        # Click save
        save_btn = profile_page.nametowidget('save_button')
        save_btn.invoke()
        
        # Verify database call
        self.mock_update.assert_called_once_with(
            '123',
            {
                'name': 'Updated Name',
                'email': 'updated@example.com'
            }
        )
    
    def test_password_change(self):
        """Test password change functionality."""
        # Set up verify_user mock
        self.mock_verify.return_value = True
        
        # Show profile page
        profile_page = show_profile(self.user_data)
        
        # Fill password fields
        current_pw = profile_page.nametowidget('current_password')
        new_pw = profile_page.nametowidget('new_password')
        confirm_pw = profile_page.nametowidget('confirm_password')
        
        current_pw.insert(0, 'oldpass123')
        new_pw.insert(0, 'Newpass123!')
        confirm_pw.insert(0, 'Newpass123!')
        
        # Click save
        save_btn = profile_page.nametowidget('save_button')
        save_btn.invoke()
        
        # Verify password validation and update
        self.mock_verify.assert_called_once_with(
            'test@example.com',
            'oldpass123'
        )
        
        self.mock_set_password.assert_called_once_with(
            '123',
            'Newpass123!'
        )
    
    def test_password_policy(self):
        """Test password policy enforcement."""
        profile_page = show_profile(self.user_data)
        
        # Fill password fields with weak password
        current_pw = profile_page.nametowidget('current_password')
        new_pw = profile_page.nametowidget('new_password')
        confirm_pw = profile_page.nametowidget('confirm_password')
        
        current_pw.insert(0, 'oldpass123')
        new_pw.insert(0, 'weak')
        confirm_pw.insert(0, 'weak')
        
        # Click save
        save_btn = profile_page.nametowidget('save_button')
        save_btn.invoke()
        
        # Verify password was not updated
        self.mock_set_password.assert_not_called()
        
        # Verify error message
        error_label = profile_page.nametowidget('error_label')
        self.assertIn('Password must be', error_label.cget('text'))
    
    def test_password_mismatch(self):
        """Test password confirmation mismatch."""
        profile_page = show_profile(self.user_data)
        
        # Fill password fields with mismatched passwords
        current_pw = profile_page.nametowidget('current_password')
        new_pw = profile_page.nametowidget('new_password')
        confirm_pw = profile_page.nametowidget('confirm_password')
        
        current_pw.insert(0, 'oldpass123')
        new_pw.insert(0, 'Newpass123!')
        confirm_pw.insert(0, 'DifferentPass123!')
        
        # Click save
        save_btn = profile_page.nametowidget('save_button')
        save_btn.invoke()
        
        # Verify password was not updated
        self.mock_set_password.assert_not_called()
        
        # Verify error message
        error_label = profile_page.nametowidget('error_label')
        self.assertEqual(
            'New passwords do not match',
            error_label.cget('text')
        )