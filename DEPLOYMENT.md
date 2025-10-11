# Deployment Guide - Community Development Center Platform

This guide provides step-by-step instructions for deploying the Community Development Center platform in various environments.

## 🚀 Quick Start (Development)

1. **Clone and Setup**
   ```bash
   git clone <repository-url>
   cd community-development-platform
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

2. **Initialize Database**
   ```bash
   python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
   ```

3. **Generate Sample Data (Optional)**
   ```bash
   python data/sample_data.py
   ```

4. **Run Application**
   ```bash
   python app.py
   ```

5. **Access Platform**
   - Home: http://localhost:5000
   - Survey: http://localhost:5000/survey
   - Dashboard: http://localhost:5000/dashboard
   - Analytics: http://localhost:5000/dashboard/analytics

## 🐳 Docker Deployment

### Dockerfile
```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create non-root user
RUN useradd -m -u 1000 appuser && chown -R appuser:appuser /app
USER appuser

# Expose port
EXPOSE 5000

# Set environment variables
ENV FLASK_APP=app.py
ENV FLASK_ENV=production

# Run application
CMD ["python", "app.py"]
```

### Docker Compose
```yaml
version: '3.8'

services:
  web:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_CONFIG=production
      - DATABASE_URL=postgresql://user:password@db:5432/community_dev
    depends_on:
      - db
    volumes:
      - ./data:/app/data

  db:
    image: postgres:13
    environment:
      - POSTGRES_DB=community_dev
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

## ☁️ Cloud Deployment

### Heroku Deployment

1. **Prepare for Heroku**
   ```bash
   # Create Procfile
   echo "web: python app.py" > Procfile
   
   # Create runtime.txt
   echo "python-3.11.0" > runtime.txt
   ```

2. **Deploy to Heroku**
   ```bash
   heroku create your-app-name
   heroku addons:create heroku-postgresql:hobby-dev
   git push heroku main
   heroku run python -c "from app import create_app, db; app = create_app(); app.app_context().push(); db.create_all()"
   ```

### AWS EC2 Deployment

1. **Launch EC2 Instance**
   - Ubuntu 20.04 LTS
   - t2.micro or larger
   - Security group: HTTP (80), HTTPS (443), SSH (22)

2. **Setup Server**
   ```bash
   # Update system
   sudo apt update && sudo apt upgrade -y
   
   # Install Python and dependencies
   sudo apt install python3 python3-pip python3-venv nginx -y
   
   # Clone application
   git clone <repository-url>
   cd community-development-platform
   
   # Setup virtual environment
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   
   # Install Gunicorn
   pip install gunicorn
   ```

3. **Configure Gunicorn**
   ```bash
   # Create gunicorn service file
   sudo nano /etc/systemd/system/community-dev.service
   ```
   
   ```ini
   [Unit]
   Description=Community Development Center
   After=network.target
   
   [Service]
   User=ubuntu
   Group=www-data
   WorkingDirectory=/home/ubuntu/community-development-platform
   Environment="PATH=/home/ubuntu/community-development-platform/venv/bin"
   ExecStart=/home/ubuntu/community-development-platform/venv/bin/gunicorn --workers 3 --bind unix:community-dev.sock -m 007 app:app
   
   [Install]
   WantedBy=multi-user.target
   ```

4. **Configure Nginx**
   ```nginx
   server {
       listen 80;
       server_name your-domain.com;
       
       location / {
           include proxy_params;
           proxy_pass http://unix:/home/ubuntu/community-development-platform/community-dev.sock;
       }
       
       location /static {
           alias /home/ubuntu/community-development-platform/app/static;
       }
   }
   ```

## 🗄️ Database Configuration

### SQLite (Development)
```python
DATABASE_URL=sqlite:///community_data.db
```

### PostgreSQL (Production)
```bash
# Install PostgreSQL
sudo apt install postgresql postgresql-contrib

# Create database
sudo -u postgres createdb community_dev
sudo -u postgres createuser --interactive

# Connection string
DATABASE_URL=postgresql://username:password@localhost/community_dev
```

### MySQL (Alternative)
```bash
# Install MySQL
sudo apt install mysql-server

# Create database
mysql -u root -p
CREATE DATABASE community_dev;
CREATE USER 'appuser'@'localhost' IDENTIFIED BY 'password';
GRANT ALL PRIVILEGES ON community_dev.* TO 'appuser'@'localhost';

# Connection string
DATABASE_URL=mysql://appuser:password@localhost/community_dev
```

## 🔒 Security Configuration

### Environment Variables
```bash
# Production environment
export FLASK_CONFIG=production
export SECRET_KEY=your-very-secure-secret-key
export DATABASE_URL=your-database-url

# Security headers
export FORCE_HTTPS=True
export SESSION_COOKIE_SECURE=True
```

### SSL/TLS Setup (Let's Encrypt)
```bash
# Install Certbot
sudo apt install certbot python3-certbot-nginx

# Get SSL certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo crontab -e
# Add: 0 12 * * * /usr/bin/certbot renew --quiet
```

## 📊 Monitoring and Logging

### Application Monitoring
```python
# Add to app configuration
import logging
from logging.handlers import RotatingFileHandler

if not app.debug:
    file_handler = RotatingFileHandler('logs/app.log', maxBytes=10240, backupCount=10)
    file_handler.setFormatter(logging.Formatter(
        '%(asctime)s %(levelname)s: %(message)s [in %(pathname)s:%(lineno)d]'
    ))
    file_handler.setLevel(logging.INFO)
    app.logger.addHandler(file_handler)
    app.logger.setLevel(logging.INFO)
```

### System Monitoring
```bash
# Install monitoring tools
sudo apt install htop iotop nethogs

# Monitor application
sudo systemctl status community-dev
sudo journalctl -u community-dev -f
```

## 🔄 Backup and Maintenance

### Database Backup
```bash
# PostgreSQL backup
pg_dump community_dev > backup_$(date +%Y%m%d_%H%M%S).sql

# Restore
psql community_dev < backup_file.sql
```

### Application Updates
```bash
# Pull latest changes
git pull origin main

# Update dependencies
pip install -r requirements.txt

# Restart services
sudo systemctl restart community-dev
sudo systemctl restart nginx
```

## 🧪 Testing Deployment

### Health Check Endpoints
```python
@app.route('/health')
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.utcnow()})

@app.route('/ready')
def readiness_check():
    # Check database connection
    try:
        db.session.execute('SELECT 1')
        return jsonify({'status': 'ready'})
    except:
        return jsonify({'status': 'not ready'}), 503
```

### Load Testing
```bash
# Install Apache Bench
sudo apt install apache2-utils

# Test application
ab -n 1000 -c 10 http://your-domain.com/
```

## 📈 Performance Optimization

### Application Optimization
- Enable gzip compression
- Use CDN for static assets
- Implement caching (Redis/Memcached)
- Database query optimization
- Connection pooling

### Server Optimization
```bash
# Increase file limits
echo "* soft nofile 65536" >> /etc/security/limits.conf
echo "* hard nofile 65536" >> /etc/security/limits.conf

# Optimize Nginx
worker_processes auto;
worker_connections 1024;
keepalive_timeout 65;
```

## 🚨 Troubleshooting

### Common Issues

1. **Application won't start**
   ```bash
   # Check logs
   sudo journalctl -u community-dev -n 50
   
   # Verify environment
   source venv/bin/activate
   python -c "from app import create_app; print('OK')"
   ```

2. **Database connection errors**
   ```bash
   # Test database connection
   python -c "from app import create_app, db; app = create_app(); app.app_context().push(); print(db.engine.execute('SELECT 1').scalar())"
   ```

3. **Permission issues**
   ```bash
   # Fix file permissions
   sudo chown -R ubuntu:www-data /path/to/app
   sudo chmod -R 755 /path/to/app
   ```

### Support Resources
- Application logs: `/var/log/community-dev/`
- System logs: `sudo journalctl -f`
- Database logs: Check respective database documentation
- Web server logs: `/var/log/nginx/`

For additional support, please refer to the main README.md or create an issue in the project repository.