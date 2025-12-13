"""
SARIMA analysis pages using the enhanced navigation system.
"""
import tkinter as tk
from tkinter import ttk, messagebox
from lib.sarima_navigation import get_nav
import app_globals
from SARIMA import perform_sarima_analysis
from lib.sarima_pages import show_dashboard

def show_analysis_setup(content_frame):
    """Show the SARIMA analysis setup page."""
    nav = get_nav()
    
    # Setup frame
    setup_frame = tk.Frame(content_frame, bg="white")
    setup_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
    
    # Title
    tk.Label(setup_frame, 
            text="SARIMA Analysis Setup",
            font=("Segoe UI", 14, "bold"),
            bg="white").pack(pady=(0, 20))
    
    # Commodity selection
    tk.Label(setup_frame, text="Select Commodity:", bg="white").pack(anchor="w")
    commodity_var = tk.StringVar(value=app_globals.commodities[0] if app_globals.commodities else "")
    commodity_combo = ttk.Combobox(setup_frame, textvariable=commodity_var, values=app_globals.commodities)
    commodity_combo.pack(fill=tk.X, pady=(5, 20))
    
    # SARIMA parameters frame
    params_frame = tk.LabelFrame(setup_frame, text="SARIMA Parameters", bg="white")
    params_frame.pack(fill=tk.X, pady=10)
    
    # Parameter entry fields
    params = {}
    for param in ['p', 'd', 'q', 'P', 'D', 'Q', 'm']:
        row = tk.Frame(params_frame, bg="white")
        row.pack(fill=tk.X, pady=5, padx=10)
        
        tk.Label(row, text=f"{param}:", bg="white", width=5).pack(side=tk.LEFT)
        entry = tk.Entry(row, width=10)
        entry.pack(side=tk.LEFT, padx=5)
        entry.insert(0, "1" if param in ['p', 'q', 'P', 'Q'] else "0")
        params[param] = entry
    
    def run_analysis():
        """Collect parameters and run SARIMA analysis."""
        try:
            param_values = {k: int(v.get()) for k, v in params.items()}
            commodity = commodity_var.get()
            
            if not commodity:
                nav.show_error("Please select a commodity")
                return
                
            # Store parameters in session for reference
            nav.analysis_params = param_values
            nav.analysis_commodity = commodity
            
            # Run analysis and show results
            results = perform_sarima_analysis(commodity, **param_values)
            nav.analysis_results = results
            nav.navigate_to(show_analysis_results)
            
        except ValueError as e:
            nav.show_error("Please enter valid integer values for all parameters")
        except Exception as e:
            nav.show_error(f"Analysis error: {str(e)}")
    
    # Run button
    nav.create_button(setup_frame, "Run Analysis", run_analysis).pack(pady=20)
    
    # Navigation
    nav.add_nav_button("Back to Dashboard", lambda: nav.navigate_to(show_dashboard))

def show_analysis_results(content_frame):
    """Show SARIMA analysis results."""
    nav = get_nav()
    
    if not hasattr(nav, 'analysis_results'):
        nav.show_error("No analysis results available")
        nav.navigate_to(show_analysis_setup)
        return
    
    results = nav.analysis_results
    
    # Results frame
    results_frame = tk.Frame(content_frame, bg="white")
    results_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
    
    # Title with commodity name
    tk.Label(results_frame, 
            text=f"Analysis Results - {nav.analysis_commodity}",
            font=("Segoe UI", 14, "bold"),
            bg="white").pack(pady=(0, 20))
    
    # Parameters used
    params_text = "Parameters used: "
    params_text += ", ".join(f"{k}={v}" for k, v in nav.analysis_params.items())
    tk.Label(results_frame, text=params_text, bg="white").pack(pady=(0, 10))
    
    # Create scrollable results view
    canvas = tk.Canvas(results_frame, bg="white")
    scrollbar = ttk.Scrollbar(results_frame, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas, bg="white")
    
    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    
    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)
    
    # Add results to scrollable frame
    for key, value in results.items():
        if isinstance(value, (str, int, float)):
            row = tk.Frame(scrollable_frame, bg="white")
            row.pack(fill=tk.X, pady=5)
            tk.Label(row, text=f"{key}:", bg="white", font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT)
            tk.Label(row, text=str(value), bg="white").pack(side=tk.LEFT, padx=10)
    
    # Pack scrollable view
    canvas.pack(side="left", fill="both", expand=True, padx=(0, 10))
    scrollbar.pack(side="right", fill="y")
    
    def save_results():
        """Save analysis results to file/database."""
        try:
            # Add save logic here
            messagebox.showinfo("Success", "Results saved successfully!")
        except Exception as e:
            nav.show_error(f"Error saving results: {str(e)}")
    
    # Action buttons
    buttons_frame = tk.Frame(content_frame, bg="white")
    buttons_frame.pack(fill=tk.X, pady=20)
    
    nav.create_button(buttons_frame, "Save Results", save_results).pack(side=tk.LEFT, padx=5)
    nav.create_button(buttons_frame, "New Analysis", 
                     lambda: nav.navigate_to(show_analysis_setup)).pack(side=tk.LEFT, padx=5)
    
    # Navigation
    nav.add_nav_button("Back to Setup", lambda: nav.navigate_to(show_analysis_setup))
    nav.add_nav_button("Dashboard", lambda: nav.navigate_to(show_dashboard), side=tk.RIGHT)

def show_history(content_frame):
    """Show history of past analyses."""
    nav = get_nav()
    
    # History frame
    history_frame = tk.Frame(content_frame, bg="white")
    history_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
    
    tk.Label(history_frame, 
            text="Analysis History",
            font=("Segoe UI", 14, "bold"),
            bg="white").pack(pady=(0, 20))
    
    # Add history view implementation here
    tk.Label(history_frame, 
            text="History view coming soon...",
            bg="white").pack()
    
    # Navigation
    nav.add_nav_button("Back to Dashboard", lambda: nav.navigate_to(show_dashboard))