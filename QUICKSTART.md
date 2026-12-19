# Quick Start Guide

## For Beginners

### Windows Users

1. **Extract the ZIP file** to your desired location
2. **Open Command Prompt** in the project folder
3. **Run the setup script**:
   ```
   setup.bat
   ```
4. **Start the server**:
   ```
   python manage.py runserver
   ```
5. **Open your browser** and go to: http://127.0.0.1:8000/

### Linux/Mac Users

1. **Extract the ZIP file** to your desired location
2. **Open Terminal** in the project folder
3. **Make setup script executable**:
   ```bash
   chmod +x setup.sh
   ```
4. **Run the setup script**:
   ```bash
   ./setup.sh
   ```
5. **Start the server**:
   ```bash
   python manage.py runserver
   ```
6. **Open your browser** and go to: http://127.0.0.1:8000/

## Manual Setup (If Scripts Don't Work)

### Step-by-Step Commands

1. **Create virtual environment**:
   ```bash
   python -m venv venv
   ```

2. **Activate virtual environment**:
   - Windows: `venv\Scripts\activate`
   - Linux/Mac: `source venv/bin/activate`

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations**:
   ```bash
   python manage.py migrate
   ```

5. **Start server**:
   ```bash
   python manage.py runserver
   ```

## Testing the Application

### Sample Roll Numbers
The repository includes synthetic demo records. You can use the sample roll numbers below:

Examples:
- Roll No: 1 → Student 001
- Roll No: 2 → Student 002
- Roll No: 3 → Student 003

### What to Test
1. ✅ Login with valid roll number
2. ✅ View dashboard with student data
3. ✅ Check interactive graph
4. ✅ Download CSV report
5. ✅ Toggle dark mode
6. ✅ Test on mobile device
7. ✅ Logout and re-login

## Troubleshooting

### "Django not found" error
```bash
pip install django
```

### "Port already in use" error
Use a different port:
```bash
python manage.py runserver 8080
```

### CSV file error
The app uses `data/student_data.example.csv` by default. To use your own records, save them as `data/student_data.csv`; that private file is excluded from Git.

## Admin Access (Optional)

To access the admin panel:

1. Create a superuser:
   ```bash
   python manage.py createsuperuser
   ```

2. Follow the prompts to set username, email, and password

3. Visit: http://127.0.0.1:8000/admin/

## Need Help?

Check the main README.md file for detailed documentation.
