# AI Agent Instructions for SARIMA Project

## Project Overview
This is a hybrid Flutter/Python application that combines time series analysis using SARIMA (Seasonal ARIMA) with a cross-platform mobile interface. The project consists of two main components:

1. Python backend for time series analysis (`/*.py` files)
2. Flutter frontend for UI and visualization (`/lib`, `/ios`, `/android`, etc.)

## Key Components

### Python Analysis Core
- Main SARIMA implementation lives in `SARIMA.py`
- Data processing and global configurations in `app_globals.py`
- Entry points:
  - `get_started.py` for initial setup
  - `SARIMA_pages.py` for page-specific analysis logic

### Flutter Application Structure
- Main application entry point: `lib/main.dart`
- Follows standard Flutter project structure with platform-specific code in respective directories
- Cross-platform builds supported for:
  - Android (`/android`)
  - iOS (`/ios`)
  - Web (`/web`)
  - Desktop (`/windows`, `/linux`, `/macos`)

## Development Workflows

### Data Analysis
- Input data should be CSV format (see `Commodity.csv.csv` and `registrations.csv` for examples)
- SARIMA analysis typically requires:
  1. Data preprocessing
  2. Model parameter selection
  3. Forecast generation

### Testing
- Python tests available in `smoke_test.py`
- Flutter widget tests in `test/widget_test.dart`

## Project-Specific Conventions

### Data Files
- CSV files should be placed in the root directory
- Follow the naming pattern of existing files (e.g., `Commodity.csv.csv`)

### Code Organization
- Python analysis files are kept in root directory
- Flutter UI code follows standard Flutter project structure
- Platform-specific configurations are maintained in their respective directories

## Integration Points
- Python backend integrates with Flutter through file I/O and data serialization
- Results from SARIMA analysis are passed to Flutter for visualization

## Important Notes
- Ensure both Python environment and Flutter SDK are properly configured
- The project uses Flutter's multi-platform capabilities - changes should maintain cross-platform compatibility
- Time series data handling follows SARIMA methodology conventions

## Common Patterns
- Data preprocessing typically happens in Python before UI rendering
- Analysis results are formatted for Flutter consumption
- Platform-specific code is isolated in respective platform directories