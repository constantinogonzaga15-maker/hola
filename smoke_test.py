"""Smoke test for the sarima package pages.

This script initializes the shared app_globals.root as a hidden Tk root, then
imports and calls each page function in turn to ensure there are no import-time
or immediate runtime errors. It does not display UI to the user — it only
exercises the functions programmatically.
"""
import sys
import os
import traceback

# Make sure package parent is on sys.path when run directly
pkg_dir = os.path.dirname(os.path.abspath(__file__))
parent = os.path.dirname(pkg_dir)
if parent not in sys.path:
    sys.path.insert(0, parent)

from sarima import app_globals

def run_smoke():
    import tkinter as tk

    app_globals.root = tk.Tk()
    # Keep the window hidden; some widget operations require a root.
    app_globals.root.withdraw()

    try:
        from sarima.get_started import show_get_started
        from sarima.SARIMA_pages import show_login, show_register, show_home

        print('Calling show_get_started()...')
        show_get_started()
        print('OK')

        print('Calling show_login()...')
        show_login()
        print('OK')

        print('Calling show_register()...')
        show_register()
        print('OK')

        print('Calling show_home()...')
        show_home()
        print('OK')

    except Exception:
        print('Smoke test failed:')
        traceback.print_exc()
        raise
    finally:
        try:
            app_globals.root.destroy()
        except Exception:
            pass


if __name__ == '__main__':
    run_smoke()
