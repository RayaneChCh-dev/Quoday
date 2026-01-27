# Contributing to Quoday Backend

Thank you for your interest in contributing to Quoday! This document provides guidelines and instructions for contributing.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or higher
- Git
- PostgreSQL knowledge
- GraphQL understanding
- FastAPI experience (helpful but not required)

### Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/quoday.git
   cd quoday/backend
   ```

3. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Setup your `.env` file:
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

6. Initialize database:
   ```bash
   python scripts/init_db.py --seed
   ```

7. Run the development server:
   ```bash
   python run.py
   ```

---

## 🔀 Branching Strategy

- `main` - Production-ready code
- `develop` - Development branch
- `feature/*` - New features
- `bugfix/*` - Bug fixes
- `hotfix/*` - Urgent production fixes

### Creating a Branch

```bash
# For a new feature
git checkout -b feature/add-user-profiles

# For a bug fix
git checkout -b bugfix/fix-authentication-error

# For a hotfix
git checkout -b hotfix/fix-critical-security-issue
```

---

## 📝 Commit Message Guidelines

Follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples

```bash
feat(auth): add password reset functionality

Implement password reset via email with secure token generation
and expiration handling.

Closes #123
```

```bash
fix(quotes): resolve pagination offset error

Fixed an issue where offset calculation was incorrect for
quotes feed pagination.

Fixes #456
```

---

## 🏗️ Project Structure

```
backend/
├── src/
│   ├── auth/           # Authentication utilities
│   ├── config/         # Configuration and settings
│   ├── models/         # SQLAlchemy database models
│   ├── schemas/        # GraphQL schemas (Strawberry types)
│   ├── resolvers/      # GraphQL resolvers (queries & mutations)
│   ├── utils/          # Utility functions
│   └── main.py         # FastAPI application entry point
├── scripts/            # Database and utility scripts
├── tests/              # Test files (to be created)
└── requirements.txt    # Python dependencies
```

---

## 🧪 Testing Guidelines

### Writing Tests

1. Place tests in the `tests/` directory
2. Mirror the `src/` structure in `tests/`
3. Name test files with `test_` prefix
4. Use descriptive test names

Example:

```python
# tests/test_auth.py
def test_register_new_user():
    """Test that a new user can register successfully"""
    # Test implementation
    pass

def test_register_duplicate_email():
    """Test that registration fails with duplicate email"""
    # Test implementation
    pass
```

### Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::test_register_new_user
```

---

## 📐 Code Style

### Python Style Guide

- Follow [PEP 8](https://pep8.org/)
- Use type hints where appropriate
- Maximum line length: 100 characters
- Use docstrings for functions and classes

### Example

```python
from typing import Optional
from uuid import UUID


def get_user_by_id(user_id: UUID) -> Optional[User]:
    """
    Retrieve a user by their ID.

    Args:
        user_id: The UUID of the user to retrieve

    Returns:
        User object if found, None otherwise
    """
    return db.query(User).filter(User.id == user_id).first()
```

### Linting

```bash
# Run linter
flake8 src/

# Run type checker
mypy src/
```

---

## 🔒 Security Guidelines

1. **Never commit sensitive data**
   - No API keys, passwords, or secrets
   - Use environment variables
   - Keep `.env` out of git

2. **Input validation**
   - Validate all user inputs
   - Use Strawberry/Pydantic validation
   - Sanitize data before database operations

3. **Authentication**
   - Use JWT for authentication
   - Implement proper token expiration
   - Hash passwords with bcrypt

4. **SQL Injection**
   - Always use SQLAlchemy ORM
   - Never construct raw SQL with user input

5. **Error messages**
   - Don't expose sensitive information in errors
   - Log detailed errors server-side
   - Return generic errors to clients

---

## 📦 Adding Dependencies

1. Add to `requirements.txt`:
   ```
   package-name==version
   ```

2. Also update `pyproject.toml` if using Poetry

3. Document why the dependency is needed in your PR

---

## 🔄 Pull Request Process

### Before Submitting

1. ✅ Code follows style guidelines
2. ✅ Tests are written and passing
3. ✅ Documentation is updated
4. ✅ Commit messages follow conventions
5. ✅ Branch is up to date with `develop`

### PR Title Format

```
<type>: <short description>
```

Examples:
- `feat: Add user profile endpoints`
- `fix: Resolve authentication token expiration bug`
- `docs: Update API documentation`

### PR Description Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
How to test these changes

## Checklist
- [ ] Code follows project style guidelines
- [ ] Tests added/updated
- [ ] Documentation updated
- [ ] No breaking changes (or documented)

## Related Issues
Closes #123
```

### Review Process

1. Submit PR to `develop` branch
2. Wait for automated tests (CI/CD)
3. Address reviewer feedback
4. Maintain PR (rebase if needed)
5. Merge when approved

---

## 🐛 Reporting Bugs

### Bug Report Template

```markdown
**Describe the bug**
Clear and concise description

**To Reproduce**
Steps to reproduce:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
What you expected to happen

**Screenshots**
If applicable

**Environment**
- OS: [e.g. Windows 10]
- Python version: [e.g. 3.10.5]
- FastAPI version: [e.g. 0.109.0]

**Additional context**
Any other relevant information
```

---

## 💡 Feature Requests

### Feature Request Template

```markdown
**Is your feature request related to a problem?**
Clear description of the problem

**Describe the solution you'd like**
Clear description of desired feature

**Describe alternatives you've considered**
Other solutions you've thought about

**Additional context**
Mockups, examples, or references
```

---

## 📖 Documentation

### What to Document

- New features
- API changes
- Configuration options
- Setup instructions
- Troubleshooting tips

### Where to Document

- Code: Docstrings and comments
- API: README.md and QUICKSTART.md
- Architecture: Separate docs in `docs/`
- Changes: CHANGELOG.md

---

## 🤝 Code Review Guidelines

### For Authors

- Keep PRs small and focused
- Provide context in description
- Respond to feedback promptly
- Be open to suggestions

### For Reviewers

- Be constructive and respectful
- Explain the "why" behind suggestions
- Approve when standards are met
- Request changes when necessary

---

## 🎯 Development Workflow

1. **Pick an issue** from GitHub Issues
2. **Create a branch** following naming conventions
3. **Implement changes** following guidelines
4. **Write tests** for your changes
5. **Update documentation** as needed
6. **Test locally** to ensure everything works
7. **Commit changes** with conventional commits
8. **Push to your fork** and create PR
9. **Address feedback** from reviewers
10. **Celebrate** when merged! 🎉

---

## 📞 Getting Help

- **Documentation**: Check README.md and QUICKSTART.md
- **Issues**: Search existing GitHub issues
- **Discussions**: Use GitHub Discussions for questions
- **Code**: Read inline comments and docstrings

---

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the project.

---

## 🙏 Thank You

Thank you for contributing to Quoday! Your efforts help make this project better for everyone.

**Happy coding! 🚀**
