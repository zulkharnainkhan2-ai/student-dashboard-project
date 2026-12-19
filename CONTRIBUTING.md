# Contributing to Student Dashboard Portal

Thank you for your interest in contributing to the Student Dashboard Portal! This document provides guidelines and instructions for contributing.

## How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the bug
- Steps to reproduce
- Expected behavior
- Actual behavior
- Screenshots (if applicable)
- System information (OS, Python version, browser)

### Suggesting Enhancements

Enhancement suggestions are welcome! Please include:
- Clear description of the enhancement
- Use cases and benefits
- Potential implementation approach
- Any relevant mockups or examples

### Code Contributions

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**
4. **Test thoroughly**
5. **Commit with clear messages**
   ```bash
   git commit -m "Add: feature description"
   ```
6. **Push to your fork**
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Create a Pull Request**

## Development Setup

### Prerequisites
- Python 3.8+
- Git
- Virtual environment

### Setup Steps
```bash
# Clone the repository
git clone <repository-url>
cd student_dashboard_project

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Run tests
python manage.py test

# Start development server
python manage.py runserver
```

## Coding Standards

### Python Code
- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to all functions and classes
- Keep functions focused and small
- Maximum line length: 100 characters

### Example:
```python
def calculate_average_score(marks: List[int]) -> float:
    """
    Calculate the average score from a list of marks.
    
    Args:
        marks (List[int]): List of integer marks
        
    Returns:
        float: Average score rounded to 2 decimal places
    """
    if not marks:
        return 0.0
    return round(sum(marks) / len(marks), 2)
```

### Django Best Practices
- Use class-based views when appropriate
- Keep views thin, models fat
- Use Django's built-in features
- Implement proper error handling
- Use context processors for common data

### HTML/CSS
- Use semantic HTML5 elements
- Follow Bootstrap conventions
- Keep inline styles to minimum
- Use CSS classes for reusability
- Ensure responsive design

### JavaScript
- Use modern ES6+ syntax
- Add comments for complex logic
- Keep functions pure when possible
- Handle errors gracefully
- Test across browsers

## Testing

### Running Tests
```bash
# Run all tests
python manage.py test

# Run specific app tests
python manage.py test dashboard

# Run with coverage
pip install coverage
coverage run manage.py test
coverage report
```

### Writing Tests
- Write tests for all new features
- Test edge cases
- Test error handling
- Aim for >80% code coverage

### Example Test:
```python
def test_calculate_statistics(self):
    """Test statistics calculation."""
    student = StudentDataManager.get_student_by_roll_no(1)
    stats = StudentDataManager.calculate_statistics(student)
    
    self.assertIn('average_score', stats)
    self.assertGreaterEqual(stats['average_score'], 0)
    self.assertLessEqual(stats['average_score'], 100)
```

## Documentation

### Code Documentation
- Add docstrings to all functions and classes
- Update README.md for new features
- Document configuration changes
- Add inline comments for complex logic

### Documentation Format
```python
def function_name(param1: Type1, param2: Type2) -> ReturnType:
    """
    Brief description of what the function does.
    
    Longer description if needed, explaining the logic,
    use cases, and any important considerations.
    
    Args:
        param1 (Type1): Description of param1
        param2 (Type2): Description of param2
        
    Returns:
        ReturnType: Description of return value
        
    Raises:
        ExceptionType: When this exception is raised
        
    Example:
        >>> function_name(value1, value2)
        expected_output
    """
    pass
```

## Commit Message Guidelines

### Format
```
Type: Brief description (50 chars or less)

More detailed explanation if needed (wrap at 72 chars)
Include motivation for change and contrast with previous behavior

- Bullet points for multiple changes
- Use present tense ("Add feature" not "Added feature")
- Reference issues: Fixes #123, Closes #456
```

### Types
- **Add**: New feature or functionality
- **Fix**: Bug fix
- **Update**: Update existing feature
- **Remove**: Remove feature or code
- **Refactor**: Code refactoring
- **Doc**: Documentation changes
- **Test**: Test additions or changes
- **Style**: Code style changes (formatting, etc.)

### Examples
```
Add: Student search functionality

Implement search feature to find students by name or roll number.
Includes autocomplete and fuzzy matching.

Fixes #123
```

```
Fix: Dashboard graph not loading on mobile

Chart.js responsive options not properly configured.
Added maintainAspectRatio: false for mobile devices.

Closes #456
```

## Pull Request Process

1. **Update documentation** for any new features
2. **Add/update tests** to maintain coverage
3. **Follow code style** guidelines
4. **Describe changes** clearly in PR description
5. **Link related issues** using keywords (Fixes #123)
6. **Request review** from maintainers
7. **Address feedback** promptly
8. **Keep PR focused** (one feature/fix per PR)

## Feature Requests

Popular feature ideas for future versions:

### High Priority
- [ ] PDF report generation
- [ ] Email notifications
- [ ] Excel export
- [ ] Multi-user authentication
- [ ] Admin dashboard

### Medium Priority
- [ ] Performance prediction using ML
- [ ] Attendance tracking by semester
- [ ] Comparison with class average
- [ ] Parent portal access
- [ ] Mobile app version

### Low Priority
- [ ] Social features (comments, discussions)
- [ ] Gamification elements
- [ ] Custom themes
- [ ] Multiple language support
- [ ] Advanced analytics

## Code Review Checklist

Before submitting code for review, ensure:

- [ ] Code follows style guidelines
- [ ] All tests pass
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No console.log or debug code
- [ ] No hardcoded values
- [ ] Error handling implemented
- [ ] Security considerations addressed
- [ ] Performance tested
- [ ] Cross-browser compatibility checked

## Questions?

If you have questions about contributing:
- Create an issue with the "question" label
- Check existing documentation
- Review closed issues for similar questions

## License

By contributing, you agree that your contributions will be licensed under the same license as the project.

## Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation

Thank you for making Student Dashboard Portal better! 🎓
