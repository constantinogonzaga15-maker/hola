"""
User profile management page.
"""
import tkinter as tk
import app_globals
from lib.ui.profile_page import show_profile_page

def show_profile(user_data):
    """Show the user profile page."""
    return show_profile_page(user_data)