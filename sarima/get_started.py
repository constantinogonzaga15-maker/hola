"""
Compatibility shim for `sarima.get_started` that forwards to the
top-level `get_started.py` module.
"""
import importlib

try:
    _mod = importlib.import_module('get_started')
except Exception:
    try:
        from .. import get_started as _mod  # type: ignore
    except Exception:
        _mod = None

if _mod is not None:
    try:
        from get_started import *  # type: ignore
    except Exception:
        globals().update({k: getattr(_mod, k) for k in dir(_mod) if not k.startswith('_')})
    __all__ = [k for k in globals().keys() if not k.startswith('_')]
else:
    def noop(*args, **kwargs):
        raise RuntimeError('get_started shim: underlying module not found')

    show_get_started = noop
    __all__ = ['show_get_started']
