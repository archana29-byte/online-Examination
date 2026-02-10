# 🚀 ProctorAI - Quick Start Guide

## Fastest Way to Get Started (5 minutes)

### Prerequisites
- **Docker Desktop** installed and running
- **OR** Python 3.9+ and Node.js 18+ for manual setup

---

## Option 1: Docker (Recommended) ⭐

### Step 1: Start the application
```bash
# Windows
start.bat

# Linux/Mac
chmod +x start.sh
./start.sh
```

### Step 2: Access the application
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs

### That's it! 🎉

---

## Option 2: Manual Setup

### Step 1: Run setup script
```bash
# Windows
setup.bat

# Linux/Mac
chmod +x setup.sh
./setup.sh
```

### Step 2: Start MongoDB
```bash
# Install and start MongoDB locally
# Or use MongoDB Atlas (update DATABASE_URL in backend/.env)
```

### Step 3: Start Backend
```bash
cd backend
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate

uvicorn app.main:app --reload
```

### Step 4: Start Frontend (new terminal)
```bash
cd frontend
npm run dev
```

---

## First Time Usage

### 1. Create Admin Account
- Go to http://localhost:3000/register
- Fill in details and select **Admin** role
- Click "Create Account"

### 2. Create Your First Exam
Use the API documentation at http://localhost:8000/docs

1. Click on **POST /api/exams**
2. Click "Try it out"
3. Use this example:

```json
{
  "title": "Sample Midterm Exam",
  "description": "This is a test exam",
  "instructions": "Answer all questions honestly. Proctoring is active.",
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
}
```

4. Copy the returned exam ID
5. Use **PUT /api/exams/{exam_id}** to set status to "active":

```json
{
  "status": "active"
}
```

### 3. Take the Exam as Student
- Register a new account as **Student**
- Login and you'll see the exam
- Click "Start Exam"
- Grant webcam permissions
- Test the proctoring features!

### 4. Review Violations
- Login as admin
- Navigate to Admin Dashboard
- View flagged violations with evidence
- Click "Review" to see details and make decisions

---

## Testing Proctoring Features

### Trigger Violations:
1. **No Face Detected** - Cover your face
2. **Multiple Faces** - Have someone else in frame
3. **Looking Away** - Look to the side
4. **Excessive Movement** - Move your head rapidly
5. **Tab Switch** - Press Alt+Tab or Cmd+Tab
6. **Fullscreen Exit** - Press Esc

---

## Troubleshooting

### "Cannot connect to backend"
- Ensure backend is running on port 8000
- Check `NEXT_PUBLIC_API_URL` in `frontend/.env.local`

### "MongoDB connection failed"
- Ensure MongoDB is running
- Check `DATABASE_URL` in `backend/.env`
- Docker users: `docker-compose up` starts MongoDB automatically

### "Webcam not working"
- Allow camera permissions in browser
- Try a different browser (Chrome recommended)
- HTTPS required in production (localhost works in dev)

### Port conflicts
- Backend (8000), Frontend (3000), MongoDB (27017)
- Change ports in `docker-compose.yml` if needed

---

## Stop the Application

### Docker:
```bash
# Stop containers
docker-compose down

# Stop and remove data
docker-compose down -v
```

### Manual:
- Press `Ctrl+C` in each terminal

---

## What's Next?

- Read [PROJECT_OVERVIEW.md](PROJECT_OVERVIEW.md) for architecture details
- Check [DEPLOYMENT.md](DEPLOYMENT.md) for production deployment
- Explore the API at http://localhost:8000/docs

---

## Default Test Credentials

After registration, you can use these for testing:

**Admin Account:**
- Email: admin@proctorAI.test
- Password: admin123

**Student Account:**
- Email: student@proctorAI.test
- Password: student123

*(You need to create these accounts first)*

---

## Need Help?

- Check the main [README.md](README.md)
- Review [GETTING_STARTED.md](GETTING_STARTED.md) for detailed setup
- Check Docker logs: `docker-compose logs -f`

---

**Built with ❤️ for fair online assessments**
