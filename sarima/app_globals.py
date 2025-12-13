"""
Compatibility shim for `sarima.app_globals`.

Some parts of the codebase import `sarima.app_globals` while the canonical
`app_globals.py` lives at the repository root. This module re-exports the
symbols from the top-level module so package-style imports work.
"""
import importlib

try:
    _root_mod = importlib.import_module('app_globals')
except Exception:
    # Fall back to trying relative import if running as a package
    try:
        from .. import app_globals as _root_mod  # type: ignore
    except Exception:
        _root_mod = None


if _root_mod is not None:
    # Re-export commonly used symbols
    root = getattr(_root_mod, 'root', None)
    clear_frame = getattr(_root_mod, 'clear_frame', lambda: None)
    commodities = getattr(_root_mod, 'commodities', [])
    # expose the underlying module for advanced use
    __all__ = ['root', 'clear_frame', 'commodities', '_root_mod']
else:
    # Provide safe defaults so imports don't crash analysis tools; runtime
    # behavior will be limited until the real module is available.
    root = None
    def clear_frame():
        return None
    commodities = []
    __all__ = ['root', 'clear_frame', 'commodities']
