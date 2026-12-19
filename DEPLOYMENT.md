# Production Deployment Guide

## Overview
This guide will help you deploy the Student Dashboard Portal to a production environment.

## Prerequisites

- Python 3.8+
- PostgreSQL or MySQL (recommended for production)
- Web server (Nginx/Apache)
- Domain name (optional)
- SSL certificate (recommended)

## Deployment Steps

### 1. Server Setup

#### Update System
```bash
sudo apt update
sudo apt upgrade -y
```

#### Install Required Packages
```bash
sudo apt install python3-pip python3-dev libpq-dev nginx curl
```

### 2. Database Setup (PostgreSQL)

#### Install PostgreSQL
```bash
sudo apt install postgresql postgresql-contrib
```

#### Create Database and User
```bash
sudo -u postgres psql
CREATE DATABASE student_portal_db;
CREATE USER student_portal_user WITH PASSWORD 'your_password';
ALTER ROLE student_portal_user SET client_encoding TO 'utf8';
ALTER ROLE student_portal_user SET default_transaction_isolation TO 'read committed';
ALTER ROLE student_portal_user SET timezone TO 'Asia/Kolkata';
GRANT ALL PRIVILEGES ON DATABASE student_portal_db TO student_portal_user;
\q
```

### 3. Application Setup

#### Clone/Upload Project
```bash
cd /var/www/
sudo mkdir student_portal
sudo chown $USER:$USER student_portal
cd student_portal
# Upload your project files here
```

#### Create Virtual Environment
```bash
python3 -m venv venv
source venv/bin/activate
```

#### Install Dependencies
```bash
pip install -r requirements.txt
pip install gunicorn psycopg2-binary
```

#### Configure Environment Variables
```bash
nano .env
```

Add the following:
```
SECRET_KEY=your-production-secret-key-here
DEBUG=False
ALLOWED_HOSTS=yourdomain.com,www.yourdomain.com
DATABASE_URL=postgresql://student_portal_user:your_password@localhost/student_portal_db
```

#### Update settings.py for Production

Add to settings.py:
```python
import os
from pathlib import Path
from decouple import config

# Load environment variables
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=lambda v: [s.strip() for s in v.split(',')])

# Database
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'student_portal_db',
        'USER': 'student_portal_user',
        'PASSWORD': 'your_password',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}

# Security Settings
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
```

#### Run Migrations
```bash
python manage.py migrate
python manage.py collectstatic --noinput
python manage.py createsuperuser
```

### 4. Gunicorn Setup

#### Create Gunicorn Socket
```bash
sudo nano /etc/systemd/system/gunicorn.socket
```

Add:
```
[Unit]
Description=gunicorn socket

[Socket]
ListenStream=/run/gunicorn.sock

[Install]
WantedBy=sockets.target
```

#### Create Gunicorn Service
```bash
sudo nano /etc/systemd/system/gunicorn.service
```

Add:
```
[Unit]
Description=gunicorn daemon
Requires=gunicorn.socket
After=network.target

[Service]
User=your_username
Group=www-data
WorkingDirectory=/var/www/student_portal
Environment="PATH=/var/www/student_portal/venv/bin"
ExecStart=/var/www/student_portal/venv/bin/gunicorn \
          --access-logfile - \
          --workers 3 \
          --bind unix:/run/gunicorn.sock \
          student_portal.wsgi:application

[Install]
WantedBy=multi-user.target
```

#### Start Gunicorn
```bash
sudo systemctl start gunicorn.socket
sudo systemctl enable gunicorn.socket
sudo systemctl status gunicorn.socket
```

### 5. Nginx Configuration

#### Create Nginx Config
```bash
sudo nano /etc/nginx/sites-available/student_portal
```

Add:
```nginx
server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;

    location = /favicon.ico { access_log off; log_not_found off; }
    
    location /static/ {
        alias /var/www/student_portal/staticfiles/;
    }

    location /media/ {
        alias /var/www/student_portal/media/;
    }

    location / {
        include proxy_params;
        proxy_pass http://unix:/run/gunicorn.sock;
    }
}
```

#### Enable Site
```bash
sudo ln -s /etc/nginx/sites-available/student_portal /etc/nginx/sites-enabled
sudo nginx -t
sudo systemctl restart nginx
```

### 6. SSL Certificate (Let's Encrypt)

#### Install Certbot
```bash
sudo apt install certbot python3-certbot-nginx
```

#### Obtain Certificate
```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
```

#### Auto-renewal
```bash
sudo certbot renew --dry-run
```

### 7. Firewall Setup

```bash
sudo ufw allow 'Nginx Full'
sudo ufw allow OpenSSH
sudo ufw enable
```

### 8. Performance Optimization

#### Install Redis (for caching)
```bash
sudo apt install redis-server
```

#### Update settings.py
```python
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': 'redis://127.0.0.1:6379/1',
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}
```

### 9. Monitoring & Logging

#### Setup Log Rotation
```bash
sudo nano /etc/logrotate.d/student_portal
```

Add:
```
/var/www/student_portal/logs/*.log {
    daily
    missingok
    rotate 14
    compress
    notifempty
    create 0640 www-data www-data
}
```

#### Monitor with systemd
```bash
sudo journalctl -u gunicorn -f
```

### 10. Backup Strategy

#### Database Backup Script
```bash
#!/bin/bash
BACKUP_DIR="/var/backups/student_portal"
DATE=$(date +%Y%m%d_%H%M%S)

mkdir -p $BACKUP_DIR

# Database backup
pg_dump -U student_portal_user student_portal_db > $BACKUP_DIR/db_$DATE.sql

# CSV data backup
cp /var/www/student_portal/data/student_data.csv $BACKUP_DIR/data_$DATE.csv

# Clean old backups (keep last 30 days)
find $BACKUP_DIR -type f -mtime +30 -delete
```

#### Setup Cron Job
```bash
crontab -e
```

Add:
```
0 2 * * * /path/to/backup_script.sh
```

### 11. Maintenance Commands

#### Update Application
```bash
cd /var/www/student_portal
git pull  # if using git
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py collectstatic --noinput
sudo systemctl restart gunicorn
```

#### View Logs
```bash
sudo journalctl -u gunicorn -n 50
sudo tail -f /var/log/nginx/error.log
```

#### Restart Services
```bash
sudo systemctl restart gunicorn
sudo systemctl restart nginx
```

## Security Checklist

- [ ] DEBUG = False in production
- [ ] Strong SECRET_KEY
- [ ] ALLOWED_HOSTS properly configured
- [ ] SSL certificate installed
- [ ] Firewall configured
- [ ] Database user has limited permissions
- [ ] Regular backups configured
- [ ] Logs are monitored
- [ ] Dependencies are up to date
- [ ] CSRF and XSS protection enabled

## Performance Checklist

- [ ] Redis caching enabled
- [ ] Static files served by Nginx
- [ ] Gzip compression enabled
- [ ] Database indexes optimized
- [ ] Gunicorn workers configured
- [ ] CDN for static assets (optional)

## Troubleshooting

### Gunicorn not starting
```bash
sudo systemctl status gunicorn
sudo journalctl -u gunicorn
```

### Nginx errors
```bash
sudo nginx -t
sudo tail -f /var/log/nginx/error.log
```

### Database connection issues
```bash
sudo -u postgres psql
\l  # List databases
\du # List users
```

### Static files not loading
```bash
python manage.py collectstatic --noinput
sudo chown -R www-data:www-data /var/www/student_portal/staticfiles/
```

## Support

For production issues:
1. Check logs: `journalctl -u gunicorn`
2. Verify services: `systemctl status gunicorn nginx`
3. Test connectivity: `curl -I http://localhost`
4. Review Django logs in configured LOG directory

---

**Important**: Always test changes in a staging environment before deploying to production!
