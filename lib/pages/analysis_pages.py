"""
Enhanced SARIMA analysis pages with modern UI components.
"""

import tkinter as tk
from lib.modern_navigation import get_nav
from lib.ui.widgets import (
    ModernInput, ModernButton, ModernCard, ModernLabel,
    ModernDropdown, ModernScrollFrame
)
from lib.ui.theme import COLORS, SPACING, TYPOGRAPHY
from lib.ui.animations import AnimationManager
import app_globals
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from datetime import datetime

def show_analysis_setup(content_frame):
    """Enhanced SARIMA analysis setup page."""
    nav = get_nav()
    
    # Create main card
    main_card = ModernCard(
        content_frame,
        title="SARIMA Analysis Setup",
        padding=(SPACING['xl'], SPACING['lg'])
    )
    setup_frame = main_card.content
    
    # Instructions
    ModernLabel(
        setup_frame,
        text="Configure your SARIMA model parameters below.",
        variant="body1",
        color="text.secondary"
    ).pack(pady=(0, SPACING['xl']))
    
    # Commodity selection
    selection_card = ModernCard(setup_frame)
    selection_frame = selection_card.content
    
    ModernLabel(
        selection_frame,
        text="Select Commodity",
        variant="h5"
    ).pack(anchor="w", pady=(0, SPACING['sm']))
    
    commodity_var = tk.StringVar(value=app_globals.commodities[0] if app_globals.commodities else "")
    commodity_dropdown = ModernDropdown(
        selection_frame,
        values=app_globals.commodities,
        width=40
    )
    commodity_dropdown.pack(fill=tk.X, pady=(0, SPACING['md']))
    
    # SARIMA parameters
    params_card = ModernCard(
        setup_frame,
        title="Model Parameters",
        padding=(SPACING['lg'], SPACING['md'])
    )
    params_frame = params_card.content
    
    # Create parameter grid
    params = {}
    param_descriptions = {
        'p': 'AR order (p)',
        'd': 'Differencing (d)',
        'q': 'MA order (q)',
        'P': 'Seasonal AR (P)',
        'D': 'Seasonal differencing (D)',
        'Q': 'Seasonal MA (Q)',
        'm': 'Seasonal period (m)'
    }
    
    # Create two columns for parameters
    left_frame = tk.Frame(params_frame, bg=COLORS['background']['paper'])
    left_frame.pack(side=tk.LEFT, expand=True, padx=SPACING['md'])
    
    right_frame = tk.Frame(params_frame, bg=COLORS['background']['paper'])
    right_frame.pack(side=tk.LEFT, expand=True, padx=SPACING['md'])
    
    for i, (param, desc) in enumerate(param_descriptions.items()):
        # Alternate between left and right frames
        parent = left_frame if i < 4 else right_frame
        
        frame = tk.Frame(parent, bg=COLORS['background']['paper'])
        frame.pack(pady=SPACING['sm'])
        
        ModernLabel(
            frame,
            text=desc,
            variant="body2",
            color="text.secondary"
        ).pack(anchor="w")
        
        params[param] = ModernInput(frame, f"Enter {param}")
        params[param].pack()
        params[param].set("1" if param in ['p', 'q', 'P', 'Q'] else "0")
    
    def validate_params():
        """Validate parameter inputs."""
        try:
            values = {k: int(v.get()) for k, v in params.items()}
            
            # Basic validation rules
            if values['d'] + values['D'] > 2:
                raise ValueError("Total differencing (d + D) should not exceed 2")
            if values['m'] <= 0:
                raise ValueError("Seasonal period (m) must be positive")
            if any(v < 0 for v in values.values()):
                raise ValueError("Parameters cannot be negative")
            
            return values
        except ValueError as e:
            nav.show_error(str(e))
            return None
    
    def run_analysis():
        """Run SARIMA analysis with loading state."""
        param_values = validate_params()
        if not param_values:
            return
        
        commodity = commodity_dropdown.get()
        if not commodity:
            nav.show_error("Please select a commodity")
            return
        
        # Store parameters in session
        nav.analysis_params = param_values
        nav.analysis_commodity = commodity
        
        # Show loading state
        nav.show_loading("Running SARIMA analysis...")
        
        try:
            # Run analysis in background
            def execute():
                from SARIMA import perform_sarima_analysis
                results = perform_sarima_analysis(commodity, **param_values)
                nav.analysis_results = results
                
                # Navigate to results page
                nav.navigate_to(show_analysis_results)
            
            # Use after to prevent UI freeze
            content_frame.after(100, execute)
            
        except Exception as e:
            nav.hide_loading()
            nav.show_error(f"Analysis error: {str(e)}")
    
    # Action buttons
    button_frame = tk.Frame(setup_frame, bg=COLORS['background']['paper'])
    button_frame.pack(pady=SPACING['xl'])
    
    ModernButton(
        button_frame,
        "Run Analysis",
        run_analysis,
        variant="primary",
        width=200
    ).pack(side=tk.LEFT, padx=SPACING['sm'])
    
    ModernButton(
        button_frame,
        "Reset",
        lambda: [p.set("0") for p in params.values()],
        variant="secondary",
        width=150
    ).pack(side=tk.LEFT, padx=SPACING['sm'])

def show_analysis_results(content_frame):
    """Enhanced SARIMA analysis results page."""
    nav = get_nav()
    
    if not hasattr(nav, 'analysis_results'):
        nav.show_error("No analysis results available")
        nav.navigate_to(show_analysis_setup)
        return
    
    results = nav.analysis_results
    
    # Create main layout
    main_card = ModernCard(
        content_frame,
        title=f"Analysis Results - {nav.analysis_commodity}",
        padding=(SPACING['xl'], SPACING['lg'])
    )
    results_frame = main_card.content
    
    # Parameters summary
    params_text = "Model: SARIMA"
    params_text += "".join([f"({nav.analysis_params[p]})" for p in ['p', 'd', 'q']])
    params_text += "".join([f"({nav.analysis_params[p]})" for p in ['P', 'D', 'Q']])
    params_text += f"[{nav.analysis_params['m']}]"
    
    ModernLabel(
        results_frame,
        text=params_text,
        variant="body1",
        color="text.secondary"
    ).pack(pady=(0, SPACING['xl']))
    
    # Create two columns
    left_frame = tk.Frame(results_frame, bg=COLORS['background']['paper'])
    left_frame.pack(side=tk.LEFT, expand=True, padx=SPACING['md'])
    
    right_frame = tk.Frame(results_frame, bg=COLORS['background']['paper'])
    right_frame.pack(side=tk.LEFT, expand=True, padx=SPACING['md'])
    
    # Metrics card on the left
    metrics_card = ModernCard(left_frame, title="Model Metrics")
    metrics_frame = metrics_card.content
    
    for key, value in results.items():
        if isinstance(value, (int, float, str)):
            row = tk.Frame(metrics_frame, bg=COLORS['background']['paper'])
            row.pack(fill=tk.X, pady=SPACING['xs'])
            
            ModernLabel(
                row,
                text=f"{key}:",
                variant="body2",
                color="text.secondary"
            ).pack(side=tk.LEFT)
            
            ModernLabel(
                row,
                text=str(value),
                variant="body1"
            ).pack(side=tk.RIGHT)
    
    # Forecast plot on the right
    if 'forecast_data' in results:
        plot_card = ModernCard(right_frame, title="Forecast Plot")
        plot_frame = plot_card.content
        
        fig, ax = plt.subplots(figsize=(8, 6))
        # Add plotting code here based on your forecast data
        canvas = FigureCanvasTkAgg(fig, master=plot_frame)
        canvas.draw()
        canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
    
    # Action buttons
    button_frame = tk.Frame(results_frame, bg=COLORS['background']['paper'])
    button_frame.pack(pady=SPACING['xl'], side=tk.BOTTOM)
    
    def save_results():
        """Save analysis results and show confirmation."""
        try:
            # Add save logic here
            nav.show_success("Results saved successfully!")
            
            # Add to history
            nav.save_analysis_result({
                'commodity': nav.analysis_commodity,
                'parameters': nav.analysis_params,
                'results': nav.analysis_results,
                'timestamp': datetime.now()
            })
        except Exception as e:
            nav.show_error(f"Error saving results: {str(e)}")
    
    ModernButton(
        button_frame,
        "Save Results",
        save_results,
        variant="primary",
        width=150
    ).pack(side=tk.LEFT, padx=SPACING['sm'])
    
    ModernButton(
        button_frame,
        "New Analysis",
        lambda: nav.navigate_to(show_analysis_setup),
        variant="secondary",
        width=150
    ).pack(side=tk.LEFT, padx=SPACING['sm'])
    
    # Animate entrance
    AnimationManager.fade_in(results_frame)