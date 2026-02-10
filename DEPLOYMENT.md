# ProctorAI - Deployment Guide

## Table of Contents
1. [Docker Deployment](#docker-deployment)
2. [AWS Deployment](#aws-deployment)
3. [Environment Configuration](#environment-configuration)
4. [Security Checklist](#security-checklist)
5. [Monitoring and Logging](#monitoring-and-logging)

## Docker Deployment

### Production Build

```bash
# Build production images
docker-compose -f docker-compose.prod.yml build

# Start services
docker-compose -f docker-compose.prod.yml up -d

# View logs
docker-compose -f docker-compose.prod.yml logs -f
```

### Environment Variables for Production

Create a `.env` file in the project root:

```env
# MongoDB
MONGO_ROOT_USERNAME=admin
MONGO_ROOT_PASSWORD=your-secure-password-here
DATABASE_URL=mongodb://admin:your-secure-password-here@mongodb:27017/proctoring?authSource=admin

# JWT
JWT_SECRET=your-256-bit-secret-key-change-this-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# CORS
CORS_ORIGINS=https://yourdomain.com,https://www.yourdomain.com

# AWS S3 (Optional but recommended for production)
AWS_ACCESS_KEY_ID=your-aws-access-key
AWS_SECRET_ACCESS_KEY=your-aws-secret-key
AWS_S3_BUCKET=proctorAI-evidence
AWS_REGION=us-east-1

# Frontend
NEXT_PUBLIC_API_URL=https://api.yourdomain.com
NEXT_PUBLIC_WS_URL=wss://api.yourdomain.com
```

## AWS Deployment

### Option 1: AWS EC2 with Docker

1. **Launch EC2 Instance**
```bash
# Recommended: t3.medium or larger
# OS: Ubuntu 22.04 LTS
# Storage: 50GB+ for evidence storage
```

2. **Install Docker and Docker Compose**
```bash
# SSH into your EC2 instance
ssh -i your-key.pem ubuntu@your-ec2-ip

# Update system
sudo apt update && sudo apt upgrade -y

# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# Add user to docker group
sudo usermod -aG docker ubuntu
```

3. **Deploy Application**
```bash
# Clone your repository
git clone <your-repo-url>
cd ProctorAI

# Set up environment variables
nano .env  # Add your production config

# Start services
docker-compose -f docker-compose.prod.yml up -d
```

4. **Configure Security Groups**
- Port 80 (HTTP)
- Port 443 (HTTPS)
- Port 22 (SSH) - Restrict to your IP

### Option 2: AWS ECS (Elastic Container Service)

1. **Push images to ECR**
```bash
# Create ECR repositories
aws ecr create-repository --repository-name proctorAI-backend
aws ecr create-repository --repository-name proctorAI-frontend

# Login to ECR
aws ecr get-login-password --region us-east-1 | docker login --username AWS --password-stdin <account-id>.dkr.ecr.us-east-1.amazonaws.com

# Build and push
docker build -t proctorAI-backend:latest -f backend/Dockerfile.prod backend/
docker tag proctorAI-backend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/proctorAI-backend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/proctorAI-backend:latest

docker build -t proctorAI-frontend:latest -f frontend/Dockerfile.prod frontend/
docker tag proctorAI-frontend:latest <account-id>.dkr.ecr.us-east-1.amazonaws.com/proctorAI-frontend:latest
docker push <account-id>.dkr.ecr.us-east-1.amazonaws.com/proctorAI-frontend:latest
```

2. **Create ECS Task Definition and Service** (Use AWS Console or CLI)

### MongoDB Setup

**Option 1: MongoDB Atlas (Recommended)**
```bash
# Create cluster at https://www.mongodb.com/cloud/atlas
# Get connection string and update DATABASE_URL
DATABASE_URL=mongodb+srv://username:password@cluster.mongodb.net/proctoring?retryWrites=true&w=majority
```

**Option 2: Self-hosted on EC2**
```bash
# Install MongoDB
wget -qO - https://www.mongodb.org/static/pgp/server-6.0.asc | sudo apt-key add -
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu jammy/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list
sudo apt update
sudo apt install -y mongodb-org
sudo systemctl start mongod
sudo systemctl enable mongod
```

### SSL/TLS Setup with Nginx

1. **Install Nginx**
```bash
sudo apt install nginx certbot python3-certbot-nginx -y
```

2. **Configure Nginx** (`/etc/nginx/sites-available/proctorAI`)
```nginx
upstream backend {
    server localhost:8000;
}

upstream frontend {
    server localhost:3000;
}

server {
    listen 80;
    server_name yourdomain.com www.yourdomain.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com www.yourdomain.com;

    ssl_certificate /etc/letsencrypt/live/yourdomain.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/yourdomain.com/privkey.pem;

    # Frontend
    location / {
        proxy_pass http://frontend;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }

    # Backend API
    location /api/ {
        proxy_pass http://backend;
        proxy_http_version 1.1;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header Host $host;
    }

    # Evidence files
    location /evidence/ {
        proxy_pass http://backend;
    }

    client_max_body_size 10M;
}
```

3. **Get SSL Certificate**
```bash
sudo certbot --nginx -d yourdomain.com -d www.yourdomain.com
sudo systemctl reload nginx
```

## Environment Configuration

### Production Checklist

- [ ] Strong JWT_SECRET (256-bit random string)
- [ ] Secure MongoDB password
- [ ] CORS configured for your domain only
- [ ] HTTPS enabled
- [ ] AWS S3 for evidence storage (not local filesystem)
- [ ] Rate limiting enabled
- [ ] Logging configured
- [ ] Backups scheduled

### Generate Secure Secrets

```bash
# JWT Secret (256-bit)
openssl rand -base64 32

# MongoDB Password
openssl rand -base64 24
```

## Security Checklist

### Backend Security
- [x] JWT authentication
- [x] Password hashing with bcrypt
- [x] CORS configuration
- [ ] Rate limiting (add to FastAPI)
- [x] Input validation with Pydantic
- [ ] SQL injection prevention (using MongoDB)
- [ ] File upload size limits

### Frontend Security
- [ ] XSS protection (React handles by default)
- [ ] CSRF tokens (for forms)
- [x] Secure token storage
- [x] HTTPS only in production

### Infrastructure Security
- [ ] Firewall rules (Security Groups)
- [ ] SSH key authentication only
- [ ] MongoDB authentication enabled
- [ ] Regular security updates
- [ ] Backup encryption

## Monitoring and Logging

### Application Logs

```bash
# View Docker logs
docker-compose logs -f backend
docker-compose logs -f frontend

# Save logs to file
docker-compose logs > logs/app.log
```

### AWS CloudWatch (for EC2)

```bash
# Install CloudWatch agent
wget https://s3.amazonaws.com/amazoncloudwatch-agent/ubuntu/amd64/latest/amazon-cloudwatch-agent.deb
sudo dpkg -i amazon-cloudwatch-agent.deb

# Configure and start
sudo /opt/aws/amazon-cloudwatch-agent/bin/amazon-cloudwatch-agent-ctl -a fetch-config -m ec2 -s
```

### Health Checks

```bash
# Backend health
curl https://api.yourdomain.com/health

# Frontend health
curl https://yourdomain.com
```

### Monitoring Metrics
- API response times
- Database query performance
- Violation detection accuracy
- Storage usage (evidence files)
- Server CPU/Memory usage

## Backup Strategy

### MongoDB Backups

```bash
# Automated daily backups
0 2 * * * /usr/bin/mongodump --uri="$DATABASE_URL" --out=/backups/$(date +\%Y\%m\%d)

# Backup to S3
aws s3 sync /backups/ s3://your-backup-bucket/mongodb/
```

### Evidence Files Backup

```bash
# If using local storage, sync to S3
aws s3 sync /app/evidence/ s3://your-evidence-bucket/
```

## Scaling Considerations

### Horizontal Scaling
- Use load balancer (AWS ALB/ELB)
- Multiple backend instances
- Shared evidence storage (S3)
- Centralized session management

### Vertical Scaling
- Increase EC2 instance size
- More RAM for AI detection
- Faster CPUs for video processing

## Troubleshooting

### Common Issues

**MongoDB Connection Failed**
```bash
# Check MongoDB status
sudo systemctl status mongod

# Check connection string
echo $DATABASE_URL
```

**High Memory Usage**
```bash
# Check Docker stats
docker stats

# Restart containers
docker-compose restart
```

**SSL Certificate Issues**
```bash
# Renew certificate
sudo certbot renew

# Test renewal
sudo certbot renew --dry-run
```

## Rollback Procedure

```bash
# Stop current version
docker-compose down

# Checkout previous version
git checkout <previous-commit>

# Rebuild and start
docker-compose -f docker-compose.prod.yml up -d --build
```

---

For additional support, refer to the main [README.md](README.md) or create an issue in the repository.
