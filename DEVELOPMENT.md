# SARIMA Development Setup Guide

This guide helps you set up a development environment for the SARIMA project.

## System Requirements

- **Python**: 3.8 or higher
- **Git**: Latest version
- **Operating System**: Windows, macOS, or Linux
- **RAM**: Minimum 4GB (8GB recommended for Flutter builds)
- **Disk Space**: 5GB for full development environment

## Step 1: Install Python

### Windows
1. Download from [python.org](https://www.python.org/downloads/)
2. Run installer and **check "Add Python to PATH"**
3. Verify installation:
   ```bash
   python --version
   ```

### macOS
```bash
brew install python3
```

### Linux (Ubuntu/Debian)
```bash
sudo apt-get install python3 python3-venv python3-dev
```

## Step 2: Install Git

### Windows
Download from [git-scm.com](https://git-scm.com/download/win)

### macOS
```bash
brew install git
```

### Linux
```bash
sudo apt-get install git
```

## Step 3: Clone Repository

```bash
git clone <repository-url>
cd sarima
```

## Step 4: Set Up Python Environment

### Create Virtual Environment
```bash
python -m venv venv
```

### Activate Virtual Environment

**Windows (PowerShell)**:
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt)**:
```bash
venv\Scripts\activate.bat
```

**macOS/Linux**:
```bash
source venv/bin/activate
```

### Install Dependencies
```bash
pip install -r requirements.txt
```

## Step 5: Database Setup

Initialize the database:
```bash
python -c "from sarima import db; db.init_db()"
```

This creates `sarima/sarima.db` with all required tables.

## Step 6: Environment Configuration

Create a `.env` file in the project root (optional but recommended):
```bash
# .env
SARIMA_ADMIN_USERNAME=admin
SARIMA_ADMIN_EMAIL=admin@example.com
SARIMA_ADMIN_PASSWORD=your_secure_password
SARIMA_DEV_MODE=1
```

**Note**: Add `.env` to `.gitignore` and never commit it to version control.

## Running the Application

### Desktop (Tkinter)
```bash
python SARIMA.py
```

### Tests
```bash
python smoke_test.py
```

## Flutter Setup (Optional)

For mobile/web development:

### Install Flutter SDK

1. Download from [flutter.dev](https://flutter.dev/docs/get-started/install)
2. Add to PATH and run:
   ```bash
   flutter doctor
   ```
3. Install any missing dependencies

### Run Flutter App
```bash
flutter pub get
flutter run
```

## IDE Setup

### VS Code

1. Install extensions:
   - Python (Microsoft)
   - Dart (Dart Code)
   - Flutter (Flutter)
   - SQLite (alexcvzz)

2. Create `.vscode/settings.json`:
```json
{
  "python.defaultInterpreterPath": "${workspaceFolder}/venv/bin/python",
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": true,
  "editor.formatOnSave": true,
  "[python]": {
    "editor.defaultFormatter": "ms-python.python",
    "editor.formatOnSave": true
  }
}
```

### PyCharm

1. Open project
2. Go to Settings → Project → Python Interpreter
3. Click ⚙️ → Add
4. Select "Existing Environment"
5. Browse to `venv/bin/python` (or `venv\Scripts\python.exe` on Windows)

## Common Commands

```bash
# Activate environment
source venv/bin/activate  # macOS/Linux
venv\Scripts\activate     # Windows

# Run tests
python smoke_test.py

# Install new package
pip install package-name
pip freeze > requirements.txt

# Run application
python SARIMA.py

# Deactivate environment
deactivate

# Reset database
rm sarima/sarima.db
python -c "from sarima import db; db.init_db()"
```

## Troubleshooting

### ModuleNotFoundError
```bash
# Ensure virtual environment is activated
pip install -r requirements.txt
```

### Permission Denied (macOS/Linux)
```bash
chmod +x SARIMA.py
python SARIMA.py
```

### Database Locked
```bash
# Delete and reinitialize database
rm sarima/sarima.db
python -c "from sarima import db; db.init_db()"
```

### Git not found
- Reinstall Git from [git-scm.com](https://git-scm.com)
- Restart terminal/IDE after installation

## Next Steps

1. Read [CONTRIBUTING.md](CONTRIBUTING.md) for contribution guidelines
2. Review [README.md](README.md) for feature overview
3. Run `python smoke_test.py` to verify setup
4. Create a feature branch and start developing!

## Getting Help

- Check existing [GitHub Issues](https://github.com/your-repo/issues)
- Create a new issue with detailed description
- Ask in discussions or pull request comments
