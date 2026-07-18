# Aegis × ContextOS - Docker Deployment Guide

This guide provides step-by-step instructions to deploy the Aegis × ContextOS application using Docker to various cloud platforms or your own server.

## Prerequisites

- Docker and Docker Compose installed
- Git installed
- A cloud hosting account (Railway, Render, DigitalOcean, AWS, etc.) or your own server
- A domain name (optional but recommended)

## Quick Start - Local Deployment

### 1. Clone the Repository

```bash
git clone https://github.com/vvsanjay/aegis-contextoss.git
cd aegis-contextoss
```

### 2. Set Environment Variables

Create a `.env` file in the root directory:

```bash
# Database Configuration
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_secure_password_here
POSTGRES_DB=aegis

# Backend Configuration
DATABASE_URL=postgresql://postgres:your_secure_password_here@db:5432/aegis
REDIS_URL=redis://redis:6379/0
SECRET_KEY=your_super_secret_key_change_this_in_production

# Frontend Configuration
VITE_API_URL=http://localhost:8000/api/v1
```

### 3. Build and Run with Docker Compose

```bash
docker compose -f infrastructure/docker-compose.yml up --build
```

The application will be accessible at:
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

## Cloud Deployment Options

### Option 1: Railway.app

Railway is the easiest option for deploying Docker containers.

#### Steps:

1. **Sign up at [Railway.app](https://railway.app)**

2. **Connect your GitHub repository:**
   - Create a new project
   - Select "Deploy from GitHub"
   - Connect your `aegis-contextoss` repository

3. **Configure services:**
   - Railway will detect the `docker-compose.yml` file
   - Set environment variables in the Railway dashboard:
     - `POSTGRES_PASSWORD`
     - `SECRET_KEY`
     - `DATABASE_URL`
     - `REDIS_URL`

4. **Deploy:**
   - Railway will automatically build and deploy your services
   - Your application will be accessible at a Railway-provided URL

5. **Custom Domain (Optional):**
   - In Railway dashboard, go to Settings
   - Add your custom domain

### Option 2: Render.com

Render provides free tier hosting with automatic deployments.

#### Steps:

1. **Sign up at [Render.com](https://render.com)**

2. **Create a new Web Service:**
   - Select "Deploy from GitHub"
   - Connect your repository
   - Select the `aegis-contextoss` repository

3. **Configure the service:**
   - **Name**: aegis-contextos-live
   - **Environment**: Docker
   - **Region**: Choose closest to your users
   - **Plan**: Free or Paid

4. **Set environment variables:**
   - Go to Environment tab
   - Add all variables from your `.env` file

5. **Deploy:**
   - Render will build and deploy automatically
   - Your app will be live at `aegis-contextos-live.onrender.com`

### Option 3: DigitalOcean App Platform

DigitalOcean offers managed Docker deployments with good pricing.

#### Steps:

1. **Sign up at [DigitalOcean](https://digitalocean.com)**

2. **Create App Platform project:**
   - Go to App Platform
   - Click "Create App"
   - Select "GitHub" as source
   - Connect your repository

3. **Configure services:**
   - DigitalOcean will detect `docker-compose.yml`
   - Configure each service (PostgreSQL, Redis, Backend, Frontend)

4. **Set environment variables:**
   - In the App Platform editor, add environment variables

5. **Deploy:**
   - Review configuration
   - Click "Deploy"

### Option 4: Self-Hosted on Your Server

Deploy on your own server (VPS, dedicated server, etc.).

#### Prerequisites:
- Ubuntu 20.04+ or similar Linux distribution
- SSH access to your server
- Domain name pointing to your server's IP

#### Steps:

1. **Connect to your server:**
   ```bash
   ssh root@your_server_ip
   ```

2. **Install Docker and Docker Compose:**
   ```bash
   curl -fsSL https://get.docker.com -o get-docker.sh
   sh get-docker.sh
   
   sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
   sudo chmod +x /usr/local/bin/docker-compose
   ```

3. **Clone the repository:**
   ```bash
   git clone https://github.com/vvsanjay/aegis-contextoss.git
   cd aegis-contextoss
   ```

4. **Create `.env` file with production values:**
   ```bash
   nano .env
   ```

5. **Create production docker-compose override:**
   ```bash
   nano docker-compose.prod.yml
   ```

   Add the following content:
   ```yaml
   services:
     frontend:
       ports:
         - "80:80"
   ```

6. **Start services:**
   ```bash
   docker compose -f infrastructure/docker-compose.yml up -d
   ```

7. **Set up SSL with Let's Encrypt (Nginx reverse proxy):**
   ```bash
   sudo apt-get install -y certbot python3-certbot-nginx
   sudo certbot certonly --standalone -d your_domain.com
   ```

8. **Configure Nginx as reverse proxy:**
   ```bash
   sudo nano /etc/nginx/sites-available/aegis
   ```

   Add:
   ```nginx
   server {
       listen 443 ssl http2;
       server_name your_domain.com;

       ssl_certificate /etc/letsencrypt/live/your_domain.com/fullchain.pem;
       ssl_certificate_key /etc/letsencrypt/live/your_domain.com/privkey.pem;

       location / {
           proxy_pass http://localhost:5173;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }

       location /api {
           proxy_pass http://localhost:8000;
           proxy_set_header Host $host;
           proxy_set_header X-Real-IP $remote_addr;
       }
   }

   server {
       listen 80;
       server_name your_domain.com;
       return 301 https://$server_name$request_uri;
   }
   ```

9. **Enable Nginx configuration:**
   ```bash
   sudo ln -s /etc/nginx/sites-available/aegis /etc/nginx/sites-enabled/
   sudo nginx -t
   sudo systemctl restart nginx
   ```

## Post-Deployment Steps

### 1. Database Migrations

After deployment, run database migrations:

```bash
docker compose -f infrastructure/docker-compose.yml exec backend alembic upgrade head
```

### 2. Create Admin User (Optional)

```bash
docker compose -f infrastructure/docker-compose.yml exec backend python -c "
from app.models.user import User
from app.database import SessionLocal
from app.core.security import get_password_hash

db = SessionLocal()
admin = User(
    email='admin@example.com',
    full_name='Admin User',
    hashed_password=get_password_hash('admin_password_here'),
    is_active=True
)
db.add(admin)
db.commit()
"
```

### 3. Health Checks

Verify all services are running:

```bash
# Check backend health
curl http://your_domain.com/api/v1/health

# Check frontend
curl http://your_domain.com/
```

## Monitoring and Maintenance

### View Logs

```bash
# All services
docker compose -f infrastructure/docker-compose.yml logs -f

# Specific service
docker compose -f infrastructure/docker-compose.yml logs -f backend
```

### Update Application

```bash
# Pull latest code
git pull origin main

# Rebuild and restart
docker compose -f infrastructure/docker-compose.yml up -d --build
```

### Backup Database

```bash
docker compose -f infrastructure/docker-compose.yml exec db pg_dump -U postgres aegis > backup.sql
```

### Restore Database

```bash
docker compose -f infrastructure/docker-compose.yml exec -T db psql -U postgres aegis < backup.sql
```

## Troubleshooting

### Port Already in Use

If port 5173 or 8000 is already in use:

```bash
# Find and kill process using port
lsof -i :5173
kill -9 <PID>
```

### Database Connection Issues

Check database logs:

```bash
docker compose -f infrastructure/docker-compose.yml logs db
```

### Frontend Not Loading

Clear browser cache and check frontend logs:

```bash
docker compose -f infrastructure/docker-compose.yml logs frontend
```

## Security Best Practices

1. **Change all default passwords** in `.env` file
2. **Use strong SECRET_KEY** - generate with: `python -c "import secrets; print(secrets.token_urlsafe(32))"`
3. **Enable HTTPS** - use Let's Encrypt for free SSL certificates
4. **Regular backups** - set up automated database backups
5. **Keep dependencies updated** - regularly update Docker images
6. **Use environment variables** - never commit secrets to git
7. **Enable firewall** - restrict access to necessary ports only

## Support

For issues or questions:
- Check the [GitHub Issues](https://github.com/vvsanjay/aegis-contextoss/issues)
- Review the [Architecture Documentation](docs/architecture.md)
- Check application logs with Docker Compose
