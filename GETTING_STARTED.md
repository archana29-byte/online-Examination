# ProctorAI - Getting Started Guide

## Prerequisites

Before running ProctorAI, ensure you have:

- **Docker & Docker Compose** installed (recommended)
- **OR** Node.js 18+ and Python 3.9+ for local development

## Quick Start with Docker

The easiest way to run the entire ProctorAI system:

```bash
# 1. Clone or navigate to the project directory
cd ProctorAI

# 2. Copy environment files
cp backend/.env.example backend/.env
cp frontend/.env.example frontend/.env.local

# 3. Start all services
docker-compose up --build
```

The application will be available at:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **MongoDB**: localhost:27017

## Default Test Accounts

After starting the system, you can create accounts or use these for testing:

**Student Account**:
- Email: student@test.com
- Password: password123

**Admin Account**:
- Email: admin@test.com
- Password: admin123

*Note: You'll need to create these accounts through the registration page first.*

## Local Development Setup

### Backend (FastAPI)

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env

# Run the server
uvicorn app.main:app --reload
```

Backend will run at: http://localhost:8000

### Frontend (Next.js)

```bash
cd frontend

# Install dependencies
npm install

# Set up environment variables
cp .env.example .env.local

# Run development server
npm run dev
```

Frontend will run at: http://localhost:3000

### Database (MongoDB)

If not using Docker, install MongoDB locally or use MongoDB Atlas:

```bash
# Using MongoDB locally (default connection)
mongodb://localhost:27017/proctoring

# Or update DATABASE_URL in backend/.env with your MongoDB connection string
```

## How to Use ProctorAI

### For Students

1. **Register** at http://localhost:3000/register
2. **Login** at http://localhost:3000/login
3. **View exams** on the dashboard
4. **Start an exam** and grant webcam permissions
5. The system will monitor:
   - Your face presence
   - Multiple people detection
   - Head movement and eye direction
   - Tab switching and window focus
   - Browser activity

### For Administrators

1. **Register as Admin** (select Admin role during registration)
2. **Login** and access the admin dashboard
3. **Create exams** with proctoring settings
4. **Review violations** with evidence
5. **Monitor active sessions** in real-time
6. **View statistics** and reports

## Creating Your First Exam (Admin)

Since the UI doesn't include exam creation yet, use the API directly:

```bash
# Login first to get a token
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"admin@test.com","password":"admin123"}'

# Use the returned token to create an exam
curl -X POST http://localhost:8000/api/exams \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{
    "title": "Sample Midterm Exam",
    "description": "Test exam for demonstration",
    "instructions": "Answer all questions. Proctoring is enabled.",
    "start_time": "2026-01-10T10:00:00",
    "end_time": "2026-01-10T12:00:00",
    "settings": {
      "duration_minutes": 60,
      "enable_face_detection": true,
      "enable_multiple_face_detection": true,
      "enable_head_movement_detection": true,
      "enable_eye_tracking": true,
      "enable_tab_switching_detection": true,
      "enable_mobile_detection": true,
      "max_violations_allowed": 10,
      "auto_submit_on_violations": false
    }
  }'

# Update exam status to "active" so students can see it
curl -X PUT http://localhost:8000/api/exams/EXAM_ID \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE" \
  -d '{"status": "active"}'
```

Or use the Swagger UI at http://localhost:8000/docs

## Testing the Proctoring System

1. **Start an exam** as a student
2. **Trigger violations**:
   - Cover your face → "No face detected"
   - Have someone else in frame → "Multiple faces"
   - Look away from screen → "Looking away"
   - Switch tabs → "Tab switch"
   - Exit fullscreen → "Fullscreen exit"
3. **View violations** in the admin dashboard
4. **Review evidence** (screenshots captured during violations)

## Environment Variables

### Backend (.env)

```env
DATABASE_URL=mongodb://admin:proctorAI2026@localhost:27017/proctoring?authSource=admin
JWT_SECRET=your-super-secret-jwt-key-change-in-production
JWT_ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ENVIRONMENT=development
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
EVIDENCE_STORAGE_PATH=./evidence
MAX_UPLOAD_SIZE=10485760
FACE_DETECTION_CONFIDENCE=0.7
MULTIPLE_FACE_THRESHOLD=2
HEAD_MOVEMENT_THRESHOLD=30
LOOKING_AWAY_THRESHOLD=45
VIOLATION_COOLDOWN_SECONDS=5
```

### Frontend (.env.local)

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## Stopping the Application

### Docker

```bash
# Stop containers
docker-compose down

# Stop and remove volumes (clears database)
docker-compose down -v
```

### Local Development

- Press `Ctrl+C` in each terminal running the backend and frontend

## Troubleshooting

### Webcam not working
- Ensure your browser has webcam permissions
- HTTPS is required in production (localhost works in development)

### MongoDB connection failed
- Ensure MongoDB is running
- Check DATABASE_URL in backend/.env

### CORS errors
- Verify CORS_ORIGINS in backend/.env includes your frontend URL

### Port already in use
- Change ports in docker-compose.yml or kill processes using the ports

## Production Deployment

For production deployment:

1. Use `docker-compose.prod.yml`
2. Set up proper environment variables
3. Use HTTPS (configure Nginx)
4. Set strong JWT_SECRET
5. Use MongoDB authentication
6. Configure AWS S3 for evidence storage
7. Set up monitoring and logging

```bash
# Production build
docker-compose -f docker-compose.prod.yml up -d
```

## API Documentation

Full API documentation is available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Support

For issues or questions:
- Check the [README.md](README.md)
- Review API documentation
- Check Docker logs: `docker-compose logs -f`

---

**Built with ❤️ for fair and secure online assessments**
