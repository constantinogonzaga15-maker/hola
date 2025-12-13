# Contributing to SARIMA

Thank you for your interest in contributing to the SARIMA project! This document provides guidelines for contributing.

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/sarima.git
   cd sarima
   ```
3. Add upstream remote:
   ```bash
   git remote add upstream https://github.com/ORIGINAL_OWNER/sarima.git
   ```
4. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   pip install -r requirements.txt
   ```

## Making Changes

1. Create a feature branch:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and test thoroughly:
   ```bash
   python smoke_test.py
   ```

3. Commit with clear, descriptive messages:
   ```bash
   git commit -m "Add/Fix/Update: Brief description of changes"
   ```

4. Push to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```

5. Submit a pull request to the main repository

## Code Style

- Follow PEP 8 guidelines
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Comment complex logic
- Keep functions focused and modular

## Testing

Before submitting a PR, ensure:
- All smoke tests pass: `python smoke_test.py`
- New features include appropriate tests
- Database migrations (if any) are tested
- UI changes don't break existing functionality

## Reporting Bugs

When reporting bugs, include:
- Python version and OS
- Steps to reproduce the issue
- Expected vs actual behavior
- Error messages or logs
- Screenshots (if UI-related)

## Feature Requests

When requesting features:
- Describe the use case clearly
- Explain why this feature would be useful
- Provide examples or mockups if possible
- Note any potential security implications

## Questions?

Feel free to open an issue for questions or discussions.

## License

By contributing, you agree that your contributions will be licensed under the MIT License.
