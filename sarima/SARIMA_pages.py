"""
Compatibility shim for `sarima.SARIMA_pages` to re-export symbols from the
top-level `SARIMA_pages.py` module. This keeps package-style imports working
without moving the original files.
"""
import importlib

try:
    _mod = importlib.import_module('SARIMA_pages')
except Exception:
    try:
        from .. import SARIMA_pages as _mod  # type: ignore
    except Exception:
        _mod = None

if _mod is not None:
    # Re-export everything convenient callers may expect
    try:
        from SARIMA_pages import *  # type: ignore
    except Exception:
        # Best-effort: import attributes explicitly
        globals().update({k: getattr(_mod, k) for k in dir(_mod) if not k.startswith('_')})
    __all__ = [k for k in globals().keys() if not k.startswith('_')]
else:
    # Provide a minimal safe surface to avoid import-time failures in static
    # analysis. Callers should handle missing symbols at runtime.
    def noop(*args, **kwargs):
        raise RuntimeError('SARIMA_pages shim: underlying module not found')

    show_get_started = noop
    show_login = noop
    show_register = noop
    show_home = noop
    __all__ = ['show_get_started', 'show_login', 'show_register', 'show_home']
