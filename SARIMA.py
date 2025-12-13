import sys
import os
import tkinter as tk


# ============================================================================
# Time-Series Utilities (Core SARIMA Functions)
# ============================================================================

def parse_series(text):
    """Parse price history text into a list of floats.
    
    Handles comma or newline-separated values; skips non-numeric entries.
    """
    import re
    raw = text.strip()
    if not raw:
        return []
    # split on newlines or commas
    parts = []
    if '\n' in raw:
        parts = [p.strip() for p in raw.split('\n')]
    elif ',' in raw:
        parts = [p.strip() for p in raw.split(',')]
    else:
        parts = [raw.strip()]
    
    vals = []
    for p in parts:
        try:
            vals.append(float(p))
        except Exception:
            # skip non-numeric
            pass
    return vals


def fit_sarima_model(prices, order=(1, 1, 1), seasonal_order=(1, 1, 1, 12)):
    """Fit a SARIMA model to price data and return the fitted model and forecast function.
    
    Args:
        prices: List of numeric price values
        order: ARIMA (p, d, q) tuple
        seasonal_order: Seasonal (P, D, Q, s) tuple
    
    Returns:
        (fitted_model, forecast_function) or (None, None) on error
    """
    try:
        import pandas as pd
        from statsmodels.tsa.statespace.sarimax import SARIMAX
        
        if len(prices) < 12:
            return None, None
        
        # Create time series
        dates = pd.date_range(end=pd.Timestamp.now(), periods=len(prices), freq='M')
        ts = pd.Series(prices, index=dates)
        
        # Fit SARIMA model
        model = SARIMAX(
            ts,
            order=order,
            seasonal_order=seasonal_order,
            enforce_stationarity=False,
            enforce_invertibility=False
        )
        results = model.fit(disp=False)
        
        return results, ts
    except Exception as e:
        print(f"Error fitting SARIMA model: {e}")
        return None, None


def forecast_sarima(fitted_model, steps=12):
    """Generate forecast from a fitted SARIMA model.
    
    Args:
        fitted_model: Fitted SARIMAX results object
        steps: Number of periods to forecast
    
    Returns:
        (predicted_mean, confidence_intervals) or (None, None) on error
    """
    try:
        if fitted_model is None:
            return None, None
        
        forecast_result = fitted_model.get_forecast(steps=steps)
        predicted_mean = forecast_result.predicted_mean
        conf_int = forecast_result.conf_int()
        
        return predicted_mean, conf_int
    except Exception as e:
        print(f"Error generating forecast: {e}")
        return None, None


def check_stationarity(ts):
    """Check if a time series is stationary using ADF test.
    
    Returns True if p-value <= 0.05 (stationary).
    """
    try:
        from statsmodels.tsa.stattools import adfuller
        result = adfuller(ts.dropna())
        return result[1] <= 0.05
    except Exception:
        return False


# ============================================================================
# Application Entry Point
# ============================================================================

def main():
    """Start the SARIMA application.

    This main routine keeps imports local and robust so running the module
    from different working directories (tests, IDE) works consistently.
    """
    # Ensure project root is on sys.path so top-level imports resolve
    pkg_dir = os.path.dirname(os.path.abspath(__file__))
    if pkg_dir not in sys.path:
        sys.path.insert(0, pkg_dir)

    # Import shared globals and initializer (best-effort)
    try:
        import app_globals
    except Exception:
        app_globals = None

    # Try to import an initializer for the UI
    initialize_app = None
    try:
        # Prefer package-style import if available
        from SARIMA_pages import initialize_app as _init  # top-level module
        initialize_app = _init
    except Exception:
        try:
            from sarima.SARIMA_pages import initialize_app as _init
            initialize_app = _init
        except Exception:
            initialize_app = None

    # Ensure a Tk root exists on app_globals
    if app_globals is not None and getattr(app_globals, 'root', None) is None:
        app_globals.root = tk.Tk()

    # Fallback root if app_globals isn't available
    root = app_globals.root if (app_globals is not None and getattr(app_globals, 'root', None) is not None) else tk.Tk()
    root.title("SARIMA Analysis")
    try:
        root.geometry("800x600")
    except Exception:
        pass
    root.configure(bg="white")

    # Initialize the application UI
    if initialize_app:
        try:
            initialize_app()
        except Exception:
            # Best-effort: continue to mainloop even if initialization failed
            pass

    # If initialization didn't create any widgets (blank window), try to
    # fall back to the legacy entry point `show_get_started` to ensure the
    # user sees a UI instead of a blank window.
    try:
        should_show_get_started = False
        try:
            # If root has no children, consider it blank
            if root.winfo_children() == []:
                should_show_get_started = True
        except Exception:
            should_show_get_started = True

        if should_show_get_started:
            try:
                # Prefer package-style import
                from sarima.get_started import show_get_started as _show
            except Exception:
                try:
                    from get_started import show_get_started as _show
                except Exception:
                    _show = None

            if _show:
                try:
                    _show()
                except Exception:
                    pass
    except Exception:
        # Never let the fallback logic crash the app startup
        pass

    # Start the application main loop
    try:
        root.mainloop()
    except Exception:
        pass


if __name__ == '__main__':
    main()

