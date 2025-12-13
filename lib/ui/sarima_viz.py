"""
Specialized visualization components for SARIMA analysis.
"""

import tkinter as tk
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
from lib.ui.widgets import ModernCard, ModernLabel, ModernButton
from lib.ui.theme import COLORS, SPACING, TYPOGRAPHY

class TimeSeriesPlot(tk.Frame):
    """Interactive time series plot with zoom and pan capabilities."""
    def __init__(self, parent, title="Time Series Plot"):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.fig = Figure(figsize=(8, 5), dpi=100)
        self.fig.patch.set_facecolor(COLORS['background']['paper'])
        
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor(COLORS['background']['paper'])
        self.ax.grid(True, linestyle='--', alpha=0.7)
        
        # Create canvas
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill=tk.BOTH, expand=True)
        
        # Control panel
        self.controls = tk.Frame(self, bg=COLORS['background']['paper'])
        self.controls.pack(fill=tk.X, pady=SPACING['sm'])
        
        # Zoom buttons
        ModernButton(
            self.controls,
            "Zoom In",
            self.zoom_in,
            variant="secondary",
            width=80
        ).pack(side=tk.LEFT, padx=2)
        
        ModernButton(
            self.controls,
            "Zoom Out",
            self.zoom_out,
            variant="secondary",
            width=80
        ).pack(side=tk.LEFT, padx=2)
        
        ModernButton(
            self.controls,
            "Reset",
            self.reset_view,
            variant="secondary",
            width=80
        ).pack(side=tk.LEFT, padx=2)
        
        # Store original view limits
        self.original_xlim = None
        self.original_ylim = None
    
    def plot_series(self, dates, values, label=None, color=None):
        """Plot time series data."""
        self.ax.clear()
        self.ax.plot(dates, values, label=label, color=color or COLORS['primary']['main'])
        if label:
            self.ax.legend()
        
        self.ax.grid(True, linestyle='--', alpha=0.7)
        self.original_xlim = self.ax.get_xlim()
        self.original_ylim = self.ax.get_ylim()
        
        self.canvas.draw()
    
    def zoom_in(self):
        """Zoom in on the plot."""
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        
        xrange = xlim[1] - xlim[0]
        yrange = ylim[1] - ylim[0]
        
        self.ax.set_xlim(xlim[0] + xrange*0.1, xlim[1] - xrange*0.1)
        self.ax.set_ylim(ylim[0] + yrange*0.1, ylim[1] - yrange*0.1)
        
        self.canvas.draw()
    
    def zoom_out(self):
        """Zoom out on the plot."""
        xlim = self.ax.get_xlim()
        ylim = self.ax.get_ylim()
        
        xrange = xlim[1] - xlim[0]
        yrange = ylim[1] - ylim[0]
        
        self.ax.set_xlim(xlim[0] - xrange*0.1, xlim[1] + xrange*0.1)
        self.ax.set_ylim(ylim[0] - yrange*0.1, ylim[1] + yrange*0.1)
        
        self.canvas.draw()
    
    def reset_view(self):
        """Reset to original view."""
        if self.original_xlim and self.original_ylim:
            self.ax.set_xlim(self.original_xlim)
            self.ax.set_ylim(self.original_ylim)
            self.canvas.draw()

class DiagnosticPlots(tk.Frame):
    """SARIMA diagnostic plots including ACF, PACF, and residuals."""
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.fig = Figure(figsize=(12, 8), dpi=100)
        self.fig.patch.set_facecolor(COLORS['background']['paper'])
        
        # Create subplots
        self.axes = {
            'acf': self.fig.add_subplot(221),
            'pacf': self.fig.add_subplot(222),
            'residuals': self.fig.add_subplot(223),
            'qq': self.fig.add_subplot(224)
        }
        
        for ax in self.axes.values():
            ax.set_facecolor(COLORS['background']['paper'])
            ax.grid(True, linestyle='--', alpha=0.7)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill=tk.BOTH, expand=True)
    
    def plot_diagnostics(self, model_results):
        """Plot diagnostic plots for SARIMA model."""
        # Clear all axes
        for ax in self.axes.values():
            ax.clear()
        
        # ACF plot
        self.plot_acf(model_results.resid, self.axes['acf'])
        self.axes['acf'].set_title('Autocorrelation Function')
        
        # PACF plot
        self.plot_pacf(model_results.resid, self.axes['pacf'])
        self.axes['pacf'].set_title('Partial Autocorrelation Function')
        
        # Residuals plot
        self.axes['residuals'].plot(model_results.resid)
        self.axes['residuals'].set_title('Residuals')
        self.axes['residuals'].axhline(y=0, color='r', linestyle='--')
        
        # Q-Q plot
        from statsmodels.graphics.gofplots import ProbPlot
        ProbPlot(model_results.resid).qqplot(line='45', ax=self.axes['qq'])
        self.axes['qq'].set_title('Q-Q Plot')
        
        self.fig.tight_layout()
        self.canvas.draw()
    
    def plot_acf(self, data, ax, nlags=40):
        """Plot autocorrelation function."""
        from statsmodels.tsa.stattools import acf
        lags = np.arange(nlags + 1)
        acf_values = acf(data, nlags=nlags)
        
        ax.vlines(lags, [0], acf_values)
        ax.axhline(y=0, color='black')
        ax.axhline(y=-1.96/np.sqrt(len(data)), color='red', linestyle='--')
        ax.axhline(y=1.96/np.sqrt(len(data)), color='red', linestyle='--')
        ax.set_xlabel('Lag')
        ax.set_ylabel('ACF')
    
    def plot_pacf(self, data, ax, nlags=40):
        """Plot partial autocorrelation function."""
        from statsmodels.tsa.stattools import pacf
        lags = np.arange(nlags + 1)
        pacf_values = pacf(data, nlags=nlags)
        
        ax.vlines(lags, [0], pacf_values)
        ax.axhline(y=0, color='black')
        ax.axhline(y=-1.96/np.sqrt(len(data)), color='red', linestyle='--')
        ax.axhline(y=1.96/np.sqrt(len(data)), color='red', linestyle='--')
        ax.set_xlabel('Lag')
        ax.set_ylabel('PACF')

class ForecastPlot(tk.Frame):
    """Interactive forecast plot with confidence intervals."""
    def __init__(self, parent):
        super().__init__(parent, bg=COLORS['background']['paper'])
        
        self.fig = Figure(figsize=(10, 6), dpi=100)
        self.fig.patch.set_facecolor(COLORS['background']['paper'])
        
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor(COLORS['background']['paper'])
        self.ax.grid(True, linestyle='--', alpha=0.7)
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self)
        self.canvas_widget = self.canvas.get_tk_widget()
        self.canvas_widget.pack(fill=tk.BOTH, expand=True)
        
        # Controls for confidence interval
        self.controls = tk.Frame(self, bg=COLORS['background']['paper'])
        self.controls.pack(fill=tk.X, pady=SPACING['sm'])
        
        ModernLabel(
            self.controls,
            text="Confidence Interval:",
            variant="body2"
        ).pack(side=tk.LEFT, padx=SPACING['sm'])
        
        for ci in [0.68, 0.95, 0.99]:
            ModernButton(
                self.controls,
                f"{int(ci*100)}%",
                lambda c=ci: self.update_ci(c),
                variant="secondary",
                width=60
            ).pack(side=tk.LEFT, padx=2)
    
    def plot_forecast(self, dates, actual, forecast, ci):
        """Plot forecast with confidence intervals."""
        self.ax.clear()
        
        # Plot actual values
        self.ax.plot(dates[:len(actual)], actual, 
                    label='Actual', color=COLORS['primary']['main'])
        
        # Plot forecast
        forecast_dates = dates[len(actual)-1:]
        self.ax.plot(forecast_dates, forecast, 
                    label='Forecast', color=COLORS['secondary']['main'])
        
        # Plot confidence intervals
        if ci is not None:
            lower, upper = ci
            self.ax.fill_between(forecast_dates, lower, upper,
                               color=COLORS['secondary']['main'],
                               alpha=0.2)
        
        self.ax.legend()
        self.ax.grid(True, linestyle='--', alpha=0.7)
        self.fig.tight_layout()
        self.canvas.draw()
    
    def update_ci(self, confidence):
        """Update confidence interval level."""
        # This would be connected to your SARIMA model to update the plot
        pass

class ModelMetricsCard(ModernCard):
    """Card displaying SARIMA model metrics."""
    def __init__(self, parent, title="Model Metrics"):
        super().__init__(parent, title=title)
        
        self.metrics = {}
        self._create_layout()
    
    def _create_layout(self):
        """Create the layout for metrics display."""
        self.metrics_frame = tk.Frame(self.content, 
                                    bg=COLORS['background']['paper'])
        self.metrics_frame.pack(fill=tk.BOTH, expand=True)
    
    def update_metrics(self, metrics_dict):
        """Update displayed metrics."""
        for widget in self.metrics_frame.winfo_children():
            widget.destroy()
        
        for key, value in metrics_dict.items():
            row = tk.Frame(self.metrics_frame, bg=COLORS['background']['paper'])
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
        
        self.metrics = metrics_dict

class ModelSummaryCard(ModernCard):
    """Card displaying SARIMA model summary."""
    def __init__(self, parent):
        super().__init__(parent, title="Model Summary")
        
        self.text_widget = tk.Text(
            self.content,
            wrap=tk.WORD,
            font=TYPOGRAPHY['body2'],
            bg=COLORS['background']['paper'],
            fg=COLORS['text']['primary'],
            height=10,
            width=50
        )
        self.text_widget.pack(fill=tk.BOTH, expand=True)
    
    def update_summary(self, model_results):
        """Update the model summary text."""
        self.text_widget.delete('1.0', tk.END)
        self.text_widget.insert('1.0', str(model_results.summary()))