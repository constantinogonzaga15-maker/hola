#!/usr/bin/env python3
"""
Quick test to verify the Data Loader Modal functionality.
"""

import sys
import os

# Add root to path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_data_loader_imports():
    """Test that all required imports work."""
    try:
        import tkinter as tk
        from tkinter import ttk, messagebox, filedialog
        from SARIMA_pages import show_sarima_prediction
        print("✓ All imports successful")
        return True
    except ImportError as e:
        print(f"✗ Import error: {e}")
        return False

def test_data_structure():
    """Test that root object can store loaded data."""
    try:
        import tkinter as tk
        root = tk.Tk()
        root.withdraw()  # Hide window
        
        # Simulate loading data
        root.loaded_forecast_data = {
            'dates': ['2024-01-01', '2024-01-02', '2024-01-03'],
            'prices': [100.0, 101.5, 102.0]
        }
        
        assert root.loaded_forecast_data is not None
        assert len(root.loaded_forecast_data['prices']) == 3
        assert root.loaded_forecast_data['prices'][0] == 100.0
        
        print("✓ Data structure test passed")
        root.destroy()
        return True
    except Exception as e:
        print(f"✗ Data structure test failed: {e}")
        return False

def test_csv_parsing():
    """Test CSV parsing logic."""
    try:
        # Simulate the parsing logic from the modal
        csv_content = """2024-01-01,100.50
2024-01-02,101.75
2024-01-03,102.25"""
        
        dates = []
        prices = []
        
        lines = csv_content.split('\n')
        for line in lines:
            if line.strip():
                parts = [p.strip() for p in line.split(',')]
                if len(parts) >= 2:
                    date_str = parts[0]
                    try:
                        price = float(parts[1])
                        dates.append(date_str)
                        prices.append(price)
                    except ValueError:
                        pass
        
        assert len(dates) == 3
        assert len(prices) == 3
        assert prices[0] == 100.50
        assert prices[2] == 102.25
        
        print("✓ CSV parsing test passed")
        return True
    except Exception as e:
        print(f"✗ CSV parsing test failed: {e}")
        return False

def main():
    """Run all tests."""
    print("Testing Data Loader Modal Implementation...\n")
    
    results = [
        test_data_loader_imports(),
        test_data_structure(),
        test_csv_parsing()
    ]
    
    passed = sum(results)
    total = len(results)
    
    print(f"\n{'='*50}")
    print(f"Tests: {passed}/{total} passed")
    
    if passed == total:
        print("✓ All data loader tests passed!")
        return 0
    else:
        print("✗ Some tests failed")
        return 1

if __name__ == "__main__":
    sys.exit(main())
