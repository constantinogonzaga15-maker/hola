# SARIMA - Seasonal ARIMA Commodity Price Prediction Application

A hybrid cross-platform application combining time series forecasting with a modern user interface. Predict commodity prices using SARIMA (Seasonal ARIMA) models with a Tkinter desktop UI and Flutter mobile/web frontend.

## Features

### Core Forecasting
- **SARIMA Model**: Seasonal ARIMA implementation using `statsmodels` and optional `pmdarima` auto-parameter tuning
- **Bulk Commodity Data**: CSV/Excel import for batch analysis
- **Auto-Predictions**: Background threaded SARIMA fitting with progress tracking
- **Forecast Visualization**: Price trend predictions with confidence intervals

### User Management
- **Role-Based Access Control**: Admin and User roles with permission-based features
- **User Authentication**: Secure password hashing (bcrypt/PBKDF2)
- **Account Management**: Profile editing, password changes, email updates
- **Admin Panel**: View registered users, login history, and user statistics
- **Login Tracking**: Automatic recording of all successful logins

### UI/UX
- **Tkinter Desktop UI**: Modern styled buttons, spreadsheet-like data entry, modal dialogs
- **Flutter Mobile/Web**: Cross-platform companion app for visualization
- **Dark/Light Themes**: Adaptive theming across platforms
- **Responsive Design**: Works on desktop, mobile, web, and tablet devices

## Project Structure

```
sarima/
├── SARIMA.py                 # Main Python backend with SARIMA models
├── SARIMA_pages.py          # Tkinter UI pages (login, home, bulk-entry, account center)
├── app_globals.py           # Global state (root window, dev mode, commodities list)
├── get_started.py           # Initial setup and onboarding
├── smoke_test.py            # Automated UI tests
├── requirements.txt         # Python dependencies
│
├── sarima/
│   ├── db.py               # SQLite database layer (users, commodities, login_history)
│   ├── sarima.db           # SQLite database file
│   └── __init__.py
│
├── lib/                     # Flutter Dart code
│   └── main.dart           # Flutter app entry point
│
├── android/                 # Android platform code
├── ios/                     # iOS platform code
├── web/                     # Web platform code
├── windows/                 # Windows desktop code
├── linux/                   # Linux desktop code
└── macos/                   # macOS desktop code
```

## Installation

### Prerequisites
- **Python 3.8+**
- **Flutter SDK** (for mobile/web builds)
- **Git** (for version control)

### Python Setup

1. Clone the repository:
```bash
git clone <repository-url>
cd sarima
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize database:
```bash
python -c "from sarima import db; db.init_db()"
```

### Running the Application

**Desktop (Tkinter):**
```bash
python SARIMA.py
```

**Flutter Mobile/Web:**
```bash
flutter pub get
flutter run  # For Android/iOS/Web
```

## Configuration

### Environment Variables

Set these in your shell or `.env` file:

```bash
# Admin credentials (for initial setup)
SARIMA_ADMIN_USERNAME=admin
SARIMA_ADMIN_EMAIL=admin@example.com
SARIMA_ADMIN_PASSWORD=your_secure_password

# Development mode (enables dev shortcuts in UI)
SARIMA_DEV_MODE=0  # Set to 1 to enable dev tools
```

### Default Credentials

If no admin password is configured via environment, the system uses a default weak password (`commodity123`) for development only. **Always set a strong password in production.**

## Usage

### Login & Registration
1. Run the application
2. Choose "Get Started" or "Login"
3. For first-time setup, register a new account or use default admin credentials
4. Log in with your credentials

### Home Page
- **Search Commodities**: Find existing commodity records
- **Account Center**: Manage profile, change password, view account info
- **Bulk Entry**: Add multiple commodities and generate SARIMA forecasts
- **Admin Panel** (Admin only): View all users and their login history

### Bulk Commodity Entry
1. Click "Bulk Entry" on home page
2. **Import Data**: Upload CSV or Excel file with commodity data
3. **Manual Entry**: Add/edit rows directly in spreadsheet
4. **Predict**: Click "Start Predict" to run SARIMA analysis
5. **Monitor Progress**: Track fitting progress with live statistics
6. **Cancel**: Stop analysis at any time

### SARIMA Model Tuning
- **Default Parameters**: (1,1,1)x(1,1,1,12) for 12-month seasonality
- **Auto-Tune**: Enable to use `pmdarima.auto_arima()` for optimal parameters
- **Graceful Fallback**: If pmdarima unavailable, uses default parameters
- **Background Execution**: Prevents UI blocking during model fitting

## Database Schema

### Users Table
```sql
CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT,
    username TEXT UNIQUE,
    email TEXT,
    password_hash TEXT,
    role TEXT,
    created_at TIMESTAMP
);
```

### Commodities Table
```sql
CREATE TABLE commodities (
    id INTEGER PRIMARY KEY,
    name TEXT,
    brand TEXT,
    size TEXT,
    price REAL,
    category TEXT,
    created_at TIMESTAMP
);
```

### Login History Table
```sql
CREATE TABLE login_history (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    username TEXT,
    login_time TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
```

## Development

### Running Tests

```bash
python smoke_test.py
```

Tests verify:
- Page navigation and UI rendering
- User registration and login flows
- Admin panel functionality
- Account management features

### Dev Mode

Enable development shortcuts:
```bash
set SARIMA_DEV_MODE=1  # Windows
export SARIMA_DEV_MODE=1  # macOS/Linux
python SARIMA.py
```

Dev-mode adds shortcuts to admin pages without bypassing authentication.

### Adding Dependencies

```bash
pip install <package-name>
pip freeze > requirements.txt
```

## Security Considerations

- **Password Storage**: Uses bcrypt (or PBKDF2 fallback) with salt
- **Admin-Only Features**: Login history and user management restricted to Admin role
- **HTTPS/TLS**: Recommended for production deployments
- **Environment Variables**: Never commit `.env` files or credentials
- **Database**: Use strong admin passwords; restrict database file access

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## Support & Issues

For bug reports or feature requests, open an issue on the repository.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Changelog

### v1.0.0 (Current)
- ✓ SARIMA forecasting with auto-tuning
- ✓ User authentication with role-based access
- ✓ Admin panel with user management
- ✓ Login history tracking
- ✓ Bulk commodity data import (CSV/Excel)
- ✓ Background prediction threading
- ✓ Tkinter desktop UI
- ✓ Flutter cross-platform support

### Planned
- [ ] Real-time price updates from external API
- [ ] Advanced SARIMA parameter visualization
- [ ] Multi-commodity comparison analysis
- [ ] Export forecast reports (PDF/Excel)
- [ ] Mobile app push notifications
- [ ] Data visualization with Plotly/Matplotlib
- Stronger password hashing (bcrypt or argon2) if you can add dependencies.

If you'd like, I can implement any of the recommendations above — tell me which one to do next.
# sarima package (refactor of SARIMA.py)

This package contains the refactored Tkinter application split across modules.

Files of interest:
- `SARIMA.py` - minimal launcher (entry point). Run this to launch the GUI.
- `get_started.py` - the welcome/get-started page.
- `SARIMA_pages.py` - login/register/home/admin pages and UI helpers.
- `app_globals.py` - shared state (single `root` Tk instance) used across pages.
- `smoke_test.py` - programmatic smoke test that imports and calls the page
  functions without showing the UI. Useful for CI or quick checks.

How to run:

PowerShell (recommended):

```powershell
python "c:\Users\Acer\programming\application\sarima\SARIMA.py"
```

Run the smoke test (non-GUI check):

```powershell
python "c:\Users\Acer\programming\application\sarima\smoke_test.py"
```

Notes:
- The launcher and smoke test add the package parent directory to `sys.path`
  at runtime so you can run them directly from the filesystem. If your editor
  shows import resolution warnings, they are only editor diagnostics — runtime
  insertion of the parent into `sys.path` ensures imports work when executed.
# sarima

A new Flutter project.

## Getting Started

This project is a starting point for a Flutter application.

A few resources to get you started if this is your first Flutter project:

- [Lab: Write your first Flutter app](https://docs.flutter.dev/get-started/codelab)
- [Cookbook: Useful Flutter samples](https://docs.flutter.dev/cookbook)

For help getting started with Flutter development, view the
[online documentation](https://docs.flutter.dev/), which offers tutorials,
samples, guidance on mobile development, and a full API reference.
