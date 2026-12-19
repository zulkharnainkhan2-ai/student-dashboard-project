# Project Structure

```
student_dashboard_project/
│
├── 📄 manage.py                           # Django management script
├── 📄 requirements.txt                    # Python dependencies
├── 📄 README.md                          # Main documentation
├── 📄 QUICKSTART.md                      # Quick start guide
├── 📄 DEPLOYMENT.md                      # Production deployment guide
├── 📄 CHANGELOG.md                       # Version history
├── 📄 .gitignore                         # Git ignore rules
├── 📄 .env.example                       # Environment variables template
├── 📄 setup.sh                           # Linux/Mac setup script
├── 📄 setup.bat                          # Windows setup script
│
├── 📁 student_portal/                    # Main project configuration
│   ├── 📄 __init__.py                    # Package initializer
│   ├── 📄 settings.py                    # Django settings
│   ├── 📄 urls.py                        # Main URL configuration
│   ├── 📄 wsgi.py                        # WSGI configuration
│   └── 📄 asgi.py                        # ASGI configuration
│
├── 📁 dashboard/                         # Dashboard application
│   ├── 📄 __init__.py                    # Package initializer
│   ├── 📄 apps.py                        # App configuration
│   ├── 📄 models.py                      # Data models
│   ├── 📄 views.py                       # View logic
│   ├── 📄 urls.py                        # Dashboard URL patterns
│   ├── 📄 utils.py                       # Data utilities
│   ├── 📄 admin.py                       # Admin configuration
│   ├── 📄 tests.py                       # Unit tests
│   └── 📁 migrations/                    # Database migrations
│       └── 📄 __init__.py
│
├── 📁 templates/                         # HTML templates
│   └── 📁 dashboard/
│       ├── 📄 base.html                  # Base template
│       ├── 📄 landing.html               # Login page
│       └── 📄 dashboard.html             # Main dashboard
│
├── 📁 static/                            # Static files
│   ├── 📁 css/                           # Custom CSS files
│   ├── 📁 js/                            # Custom JavaScript files
│   └── 📁 images/                        # Images and icons
│
├── 📁 staticfiles/                       # Collected static files (production)
│
├── 📁 media/                             # User uploaded files
│
└── 📁 data/                              # Data files
    └── 📄 student_data.csv               # Student records (100 students)

```

## Key Files Explained

### Configuration Files

- **manage.py**: Django's command-line utility for administrative tasks
- **requirements.txt**: Lists all Python packages needed
- **settings.py**: Contains all Django configuration
- **.env.example**: Template for environment variables
- **.gitignore**: Specifies files Git should ignore

### Application Files

- **views.py**: Contains all view functions (landing, dashboard, logout, etc.)
- **urls.py**: URL routing configuration
- **utils.py**: Helper functions for CSV data management
- **models.py**: Database models (currently using CSV, prepared for DB migration)
- **tests.py**: Unit and integration tests

### Template Files

- **base.html**: Base template with common elements (header, footer, scripts)
- **landing.html**: Roll number input page
- **dashboard.html**: Main student dashboard with graphs and statistics

### Data Files

- **student_data.csv**: Contains 100 student records with:
  - Roll number (1-100)
  - Personal information (name, course, section)
  - 8 semester marks
  - Attendance percentage
  - Overall result (Pass/Fail)

### Documentation Files

- **README.md**: Comprehensive project documentation
- **QUICKSTART.md**: Beginner-friendly setup guide
- **DEPLOYMENT.md**: Production deployment instructions
- **CHANGELOG.md**: Version history and updates

### Setup Scripts

- **setup.sh**: Automated setup for Linux/Mac
- **setup.bat**: Automated setup for Windows

## File Count Summary

- **Python Files**: 15
- **HTML Templates**: 3
- **Documentation Files**: 5
- **Configuration Files**: 4
- **Data Files**: 1
- **Setup Scripts**: 2

**Total Files**: ~30 files
**Total Size**: ~500 KB (without virtualenv)

## Directory Purposes

### `/student_portal/`
Main Django project configuration. Contains settings, URL routing, and WSGI/ASGI configs.

### `/dashboard/`
Core application containing all business logic, views, and utilities.

### `/templates/`
HTML templates using Django template language with Jinja2 syntax.

### `/static/`
Static assets (CSS, JS, images) served by Django in development.

### `/staticfiles/`
Collected static files for production serving (created by `collectstatic`).

### `/media/`
User-uploaded files (if any in future versions).

### `/data/`
CSV data files and other data sources.

## Database

Currently using **CSV file storage** for simplicity and portability.

For production, you can migrate to:
- PostgreSQL (recommended)
- MySQL
- SQLite (default Django database)

The `models.py` file has commented code ready for database migration.

## External Dependencies

The project uses CDN for:
- Bootstrap 5.3.2 (CSS framework)
- Bootstrap Icons 1.11.1
- Chart.js 4.4.0 (for graphs)

No local file dependencies for CSS/JS frameworks - everything loads from CDN for easier deployment and faster load times.

## Performance Considerations

- **Caching**: Implemented for CSV data
- **Lazy Loading**: Charts load progressively
- **CDN**: External resources loaded from CDN
- **Minified**: Production-ready minified assets

## Security Features

- CSRF protection enabled
- Session-based authentication
- Input validation
- SQL injection prevention (when using database)
- XSS protection
- Secure password hashing (for admin users)
