# Student Dashboard Portal

A professional Django-based web application for managing and visualizing student academic performance with an intuitive dashboard interface.

## 🎯 Features

### Core Functionality
- **Authentication Lite**: Roll number-based student authentication
- **Interactive Dashboard**: Comprehensive student performance visualization
- **Academic Performance Graph**: Chart.js powered interactive semester-wise performance tracking
- **Attendance Monitoring**: Visual progress bar with color-coded status
- **Statistical Analysis**: Average scores, best/worst semesters, performance trends
- **Report Generation**: Downloadable CSV reports
- **Responsive Design**: Mobile-friendly Bootstrap 5 interface
- **Dark Mode**: Toggle between light and dark themes

### Technical Features
- **Efficient Data Handling**: CSV-based data storage with caching
- **Clean Architecture**: Separation of concerns (views, utils, templates)
- **Error Handling**: User-friendly error messages
- **Session Management**: Secure session-based authentication
- **RESTful API**: JSON endpoint for student data
- **SEO Optimized**: Semantic HTML structure
- **Performance Optimized**: Data caching and lazy loading

## 📁 Project Structure

The checked-in CSV is synthetic demo data. Keep real student records in the ignored `data/student_data.csv` file; when that file is absent, the app uses `data/student_data.example.csv`.

```
student_dashboard_project/
│
├── manage.py                      # Django management script
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
│
├── student_portal/                # Main project configuration
│   ├── __init__.py
│   ├── settings.py               # Django settings
│   ├── urls.py                   # Main URL configuration
│   ├── wsgi.py                   # WSGI configuration
│   └── asgi.py                   # ASGI configuration
│
├── dashboard/                     # Dashboard application
│   ├── __init__.py
│   ├── apps.py                   # App configuration
│   ├── models.py                 # Data models (currently CSV-based)
│   ├── views.py                  # View logic
│   ├── urls.py                   # Dashboard URL patterns
│   ├── utils.py                  # Data management utilities
│   └── admin.py                  # Admin configuration
│
├── templates/                     # HTML templates
│   └── dashboard/
│       ├── base.html             # Base template with common elements
│       ├── landing.html          # Roll number input page
│       └── dashboard.html        # Main dashboard page
│
├── static/                        # Static files (CSS, JS, Images)
│   ├── css/
│   ├── js/
│   └── images/
│
└── data/                          # Data files
    └── student_data.example.csv   # Synthetic demo records
```

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step 1: Clone/Extract the Project
```bash
cd student_dashboard_project
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run Migrations
```bash
python manage.py migrate
```

### Step 5: Create Superuser (Optional - for admin access)
```bash
python manage.py createsuperuser
```

### Step 6: Run Development Server
```bash
python manage.py runserver
```

### Step 7: Access the Application
Open your browser and navigate to:
- **Student Portal**: http://127.0.0.1:8000/
- **Admin Panel**: http://127.0.0.1:8000/admin/

## 📊 Data Structure

The application uses a CSV file (`data/student_data.csv`) with the following structure:

| Column | Description | Type |
|--------|-------------|------|
| Roll.no | Student roll number (unique identifier) | Integer |
| Name | Student full name | String |
| Course | Course name (e.g., B.Tech CSE) | String |
| Section | Section identifier | String |
| SEM-1 to SEM-8 | Marks for each semester (0-100) | Integer |
| Attendance (%) | Overall attendance percentage | Float |
| Result | Final result (Pass/Fail) | String |

## 🎨 UI Components

### Landing Page
- Clean, modern login interface
- Roll number input with validation
- Responsive design with gradient background
- Dark mode support

### Dashboard
- **Header Section**: Student info with logout and download options
- **Statistics Cards**: Average score, highest score, best semester, performance trend
- **Student Information Card**: Personal details and result status
- **Attendance Card**: Visual progress bar with percentage
- **Performance Graph**: Interactive Chart.js line chart
- **Semester Table**: Detailed semester-wise marks with grades
- **Performance Summary**: Key performance indicators

## 🔧 Configuration

### Settings (student_portal/settings.py)

Key configurations you might want to modify:

```python
# Debug mode (set to False in production)
DEBUG = True

# Allowed hosts (add your domain in production)
ALLOWED_HOSTS = ['*']

# Time zone
TIME_ZONE = 'Asia/Kolkata'

# CSV data path
CSV_DATA_PATH = BASE_DIR / 'data' / 'student_data.csv'

# Session timeout (in seconds)
SESSION_COOKIE_AGE = 3600  # 1 hour
```

## 📱 Features Guide

### Authentication
1. Navigate to the landing page
2. Enter your roll number (e.g., 1, 2, 3...)
3. Click "Access Dashboard"

### Dashboard Navigation
- **Download Report**: Generate and download CSV report
- **Logout**: Clear session and return to landing page
- **Dark Mode Toggle**: Click the moon/sun icon in top-right corner

### Performance Analysis
The dashboard automatically calculates:
- Average score across all semesters
- Highest and lowest scores
- Best and worst performing semesters
- Performance trend (Improving/Declining/Stable)
- Passing percentage

## 🔌 API Endpoints

### GET `/api/student-data/`
Returns JSON data for the authenticated student.

**Response Example:**
```json
{
  "student": {
    "roll_no": 1,
    "name": "John Doe",
    "course": "B.Tech CSE",
    "section": "A",
    "sem1": 74,
    ...
    "attendance": 92.0,
    "result": "Pass"
  },
  "statistics": {
    "average_score": 78.25,
    "max_score": 94,
    "min_score": 37,
    "best_semester": 4,
    "worst_semester": 3,
    "passing_percentage": 75.0
  },
  "performance_trend": "Improving"
}
```

## 🎯 Grading System

| Marks Range | Grade | Color |
|-------------|-------|-------|
| 80-100 | A+ | Green (Success) |
| 70-79 | A | Green (Success) |
| 60-69 | B+ | Blue (Primary) |
| 50-59 | B | Info |
| 40-49 | C | Warning (Yellow) |
| 0-39 | F | Danger (Red) |

## 🛡️ Security Features

- Session-based authentication
- CSRF protection enabled
- Input validation
- SQL injection prevention (using Django ORM patterns)
- XSS protection
- Secure password hashing (for admin users)

## 🚀 Production Deployment

### Pre-deployment Checklist
1. Set `DEBUG = False` in settings.py
2. Update `ALLOWED_HOSTS` with your domain
3. Configure a production database (PostgreSQL/MySQL)
4. Set up static file serving (WhiteNoise/Nginx)
5. Use environment variables for secrets
6. Set up HTTPS/SSL
7. Configure proper logging
8. Run `python manage.py collectstatic`

### Environment Variables (Recommended)
Create a `.env` file:
```
SECRET_KEY=your-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=your-database-url
```

## 🧪 Testing

### Manual Testing
1. Test roll number validation (valid/invalid)
2. Test dashboard data display
3. Test CSV report download
4. Test logout functionality
5. Test dark mode toggle
6. Test responsive design on mobile
7. Test graph interactivity

## 📈 Future Enhancements

Potential features for future versions:
- [ ] PDF report generation (using ReportLab)
- [ ] Email notifications
- [ ] Multi-user authentication
- [ ] Admin dashboard for managing students
- [ ] Comparison with class average
- [ ] Attendance tracking by semester
- [ ] Export to Excel format
- [ ] Performance predictions using ML
- [ ] Parent portal access

## 🐛 Troubleshooting

### Common Issues

**Issue**: "CSV file not found"
**Solution**: Ensure `data/student_data.csv` exists and path in settings is correct

**Issue**: Static files not loading
**Solution**: Run `python manage.py collectstatic`

**Issue**: Session expires too quickly
**Solution**: Increase `SESSION_COOKIE_AGE` in settings.py

**Issue**: Dark mode not persisting
**Solution**: Check browser's local storage is enabled

## 📄 License

This project is created for educational purposes. Feel free to modify and use as needed.

## 👨‍💻 Developer Notes

### Code Quality
- Follows Django best practices
- PEP 8 compliant
- Comprehensive comments
- Modular and reusable code
- Error handling throughout

### Performance
- Data caching implemented
- Lazy loading of charts
- Optimized database queries
- Minimal external dependencies

## 📞 Support

For issues or questions:
1. Check the troubleshooting section
2. Review Django documentation
3. Contact your system administrator

## 🎓 Credits

Built with:
- Django 5.0
- Bootstrap 5
- Chart.js
- Bootstrap Icons

---

**Version**: 1.0.0  
**Last Updated**: February 2024  
**Status**: Production Ready
