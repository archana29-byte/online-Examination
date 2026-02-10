# ProctorAI - Complete System Overview

## 🎯 Project Summary

ProctorAI is a production-ready, AI-powered online examination proctoring system designed to prevent cheating through automated monitoring and violation detection. Built with modern technologies, it provides real-time video analysis, browser activity tracking, and comprehensive admin review capabilities.

## 🏗️ Architecture

### System Components

```
ProctorAI/
├── Backend (FastAPI + Python)
│   ├── RESTful API endpoints
│   ├── JWT authentication
│   ├── AI video analysis (OpenCV, MediaPipe)
│   ├── MongoDB database integration
│   └── Evidence storage system
│
├── Frontend (Next.js + React)
│   ├── Student exam interface
│   ├── Admin dashboard
│   ├── Real-time webcam monitoring
│   ├── Browser activity detection
│   └── Authentication pages
│
├── Database (MongoDB)
│   ├── Users collection
│   ├── Exams collection
│   ├── Sessions collection
│   ├── Violations collection
│   └── Evidence collection
│
└── Infrastructure
    ├── Docker containerization
    ├── Nginx reverse proxy
    └── Cloud deployment configs
```

## 🚀 Key Features Implemented

### 1. AI-Powered Video Analysis
- **Face Detection**: MediaPipe-based real-time face detection
- **Multiple Person Detection**: Flags when more than one person is visible
- **Head Pose Estimation**: Tracks head orientation (yaw, pitch, roll)
- **Looking Away Detection**: Monitors eye direction and alerts when looking off-screen
- **Movement Tracking**: Detects excessive head/body movement

**Technologies**: OpenCV, MediaPipe, NumPy
**Files**: 
- [backend/app/services/ai_detection/detector.py](backend/app/services/ai_detection/detector.py)

### 2. Browser Activity Monitoring
- **Tab Switching Detection**: Tracks visibility API changes
- **Window Focus Tracking**: Detects when browser loses focus
- **Fullscreen Monitoring**: Alerts on fullscreen exit
- **Mobile Device Detection**: Identifies mobile browsers
- **Console/DevTools Detection**: Flags developer tools usage
- **Copy/Paste Prevention**: Blocks clipboard operations
- **Right-Click Prevention**: Disables context menu

**Technologies**: JavaScript Browser APIs, React Hooks
**Files**: 
- [frontend/src/components/BrowserMonitor.tsx](frontend/src/components/BrowserMonitor.tsx)

### 3. Automated Violation Flagging
- Real-time violation detection and logging
- Automatic evidence capture (screenshots)
- Severity classification (low, medium, high, critical)
- Cooldown period to prevent spam
- Session-based violation tracking

**Files**:
- [backend/app/api/proctoring.py](backend/app/api/proctoring.py)
- [backend/app/models/violation.py](backend/app/models/violation.py)

### 4. Admin Dashboard
- Comprehensive violation review interface
- Evidence viewer with screenshots
- Student information display
- Session monitoring
- Statistics and analytics
- Review workflow (confirm/dismiss/reviewed)

**Files**:
- [frontend/src/app/admin/page.tsx](frontend/src/app/admin/page.tsx)
- [frontend/src/app/admin/violations/[id]/page.tsx](frontend/src/app/admin/violations/[id]/page.tsx)

### 5. Secure Authentication
- JWT-based authentication
- Bcrypt password hashing
- Role-based access control (student/admin)
- Protected routes
- Token refresh mechanism

**Files**:
- [backend/app/core/security.py](backend/app/core/security.py)
- [frontend/src/lib/auth.ts](frontend/src/lib/auth.ts)

### 6. Database Management
- MongoDB with Motor (async driver)
- Structured schemas with Pydantic
- Indexed collections for performance
- Relationship management
- Evidence file linking

**Files**:
- [backend/app/core/database.py](backend/app/core/database.py)
- [backend/app/models/](backend/app/models/)

### 7. Evidence Management
- Automatic screenshot capture on violations
- Organized file storage (by session)
- Image metadata tracking
- S3 integration ready
- Evidence-violation linking

**Files**:
- [backend/app/models/evidence.py](backend/app/models/evidence.py)

## 📊 Data Flow

### Exam Taking Flow
```
1. Student logs in → JWT token issued
2. Student starts exam → Session created
3. Webcam monitoring begins → Frames analyzed every 3s
4. AI detects violation → Screenshot captured
5. Violation logged → Evidence saved
6. Admin notified → Review interface updated
```

### Violation Detection Flow
```
Video Frame → AI Analysis → Violation Detection → Evidence Capture → Database Storage → Admin Review
```

## 🔧 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user info

### Exams
- `GET /api/exams` - List exams
- `POST /api/exams` - Create exam (admin)
- `GET /api/exams/{id}` - Get exam details
- `PUT /api/exams/{id}` - Update exam (admin)
- `POST /api/exams/{id}/start` - Start exam session

### Proctoring
- `POST /api/proctoring/analyze-frame` - Analyze video frame
- `POST /api/proctoring/report-violation` - Report browser violation
- `GET /api/proctoring/session/{id}/violations` - Get session violations

### Admin
- `GET /api/admin/violations` - List all violations
- `GET /api/admin/violations/{id}` - Get violation details
- `PUT /api/admin/violations/{id}/review` - Review violation
- `GET /api/admin/statistics` - Get violation statistics
- `GET /api/admin/sessions` - List exam sessions

## 🎨 User Interfaces

### Student Interface
1. **Home Page**: Feature showcase and registration
2. **Login/Register**: Authentication forms
3. **Dashboard**: List of available exams
4. **Exam Page**: 
   - Webcam monitor with live feed
   - Detection status indicators
   - Violation counter
   - Timer
   - Exam questions area
   - Browser monitoring alerts

### Admin Interface
1. **Admin Dashboard**:
   - Statistics cards
   - Pending violations list
   - Active sessions monitor
   - Analytics charts
2. **Violation Review Page**:
   - Violation details
   - Evidence gallery
   - Student information
   - Review actions (confirm/dismiss)

## 🛡️ Security Features

### Backend Security
- JWT token authentication
- Bcrypt password hashing (12 rounds)
- CORS configuration
- Input validation (Pydantic)
- File upload size limits
- SQL/NoSQL injection prevention

### Frontend Security
- XSS protection (React)
- Secure token storage
- HTTPS enforcement (production)
- Protected routes
- Role-based rendering

### Infrastructure Security
- Docker isolation
- MongoDB authentication
- Environment variable management
- Secrets management
- Network segmentation

## 📈 Detection Capabilities

### Video-Based Detection
✅ Face presence verification  
✅ Multiple people detection  
✅ Head pose estimation (yaw ±180°, pitch ±90°, roll ±90°)  
✅ Looking away detection (>45° threshold)  
✅ Excessive movement detection (>30° threshold)  

### Browser-Based Detection
✅ Tab switching (visibility API)  
✅ Window focus loss  
✅ Fullscreen exit  
✅ Mobile device usage  
✅ Copy/paste attempts  
✅ Right-click prevention  
✅ Developer console detection  

## 🔬 AI Detection Technical Details

### Face Detection Algorithm
- **Primary**: MediaPipe Face Detection (SSD MobileNet V2)
- **Fallback**: OpenCV Haar Cascade
- **Confidence Threshold**: 0.7 (configurable)
- **Processing**: Every 3 seconds
- **Resolution**: 640x480 default

### Head Pose Estimation
- **Method**: PnP (Perspective-n-Point) algorithm
- **Landmarks Used**: 6 facial key points
- **3D Model**: Generic face model
- **Output**: Euler angles (pitch, yaw, roll)

### Performance Optimization
- Cooldown period between violations (5s)
- Async processing
- Frame rate limiting
- Efficient image encoding

## 🌐 Deployment Options

### Option 1: Docker (Recommended)
```bash
docker-compose up --build
```

### Option 2: AWS EC2
- Ubuntu 22.04 LTS
- t3.medium or larger
- Docker + Docker Compose
- Nginx + Let's Encrypt SSL

### Option 3: AWS ECS
- ECR for container images
- ECS Fargate for serverless
- Application Load Balancer
- RDS or MongoDB Atlas

### Option 4: Vercel + AWS
- Frontend on Vercel
- Backend on AWS/DigitalOcean
- MongoDB Atlas
- S3 for evidence

## 📦 Technology Stack

### Backend
- **Framework**: FastAPI 0.109.0
- **Language**: Python 3.11
- **AI/ML**: OpenCV 4.9, MediaPipe 0.10.9
- **Database**: MongoDB (Motor async driver)
- **Auth**: PyJWT, Passlib (bcrypt)
- **Server**: Uvicorn with async workers

### Frontend
- **Framework**: Next.js 14 (App Router)
- **Language**: TypeScript
- **UI**: React 18, Tailwind CSS
- **Webcam**: react-webcam
- **HTTP Client**: Axios
- **Date Handling**: date-fns

### DevOps
- **Containerization**: Docker, Docker Compose
- **Reverse Proxy**: Nginx
- **SSL**: Let's Encrypt (Certbot)
- **Cloud**: AWS (EC2, S3, ECS)
- **CI/CD**: GitHub Actions (optional)

## 📊 Database Schema

### Users
```javascript
{
  _id: ObjectId,
  email: string (unique),
  full_name: string,
  role: enum ['student', 'admin', 'instructor'],
  hashed_password: string,
  created_at: datetime,
  updated_at: datetime
}
```

### Exams
```javascript
{
  _id: ObjectId,
  title: string,
  description: string,
  instructions: string,
  start_time: datetime,
  end_time: datetime,
  settings: {
    duration_minutes: number,
    enable_face_detection: boolean,
    enable_multiple_face_detection: boolean,
    enable_head_movement_detection: boolean,
    enable_eye_tracking: boolean,
    enable_tab_switching_detection: boolean,
    enable_mobile_detection: boolean,
    max_violations_allowed: number,
    auto_submit_on_violations: boolean
  },
  status: enum ['draft', 'scheduled', 'active', 'completed', 'cancelled'],
  created_by: ObjectId (ref: users),
  created_at: datetime,
  updated_at: datetime
}
```

### Violations
```javascript
{
  _id: ObjectId,
  session_id: ObjectId (ref: exam_sessions),
  violation_type: enum [
    'no_face_detected', 'multiple_faces', 'looking_away',
    'excessive_movement', 'tab_switch', 'window_blur',
    'mobile_detected', 'fullscreen_exit', 'copy_paste',
    'right_click', 'console_open'
  ],
  severity: enum ['low', 'medium', 'high', 'critical'],
  description: string,
  metadata: object,
  timestamp: datetime,
  review_status: enum ['pending', 'reviewed', 'dismissed', 'confirmed'],
  reviewed_by: ObjectId (ref: users),
  reviewed_at: datetime,
  review_notes: string,
  evidence_ids: [ObjectId] (ref: evidence)
}
```

## 🧪 Testing

### Manual Testing
1. Create admin and student accounts
2. Create an exam via API
3. Start exam as student
4. Trigger violations:
   - Cover face
   - Multiple people
   - Look away
   - Switch tabs
   - Exit fullscreen
5. Review violations as admin

### Automated Testing (Future)
- Unit tests for AI detection
- Integration tests for API
- E2E tests with Playwright
- Performance tests

## 📝 Configuration

### Environment Variables

**Backend (.env)**
```env
DATABASE_URL=mongodb://...
JWT_SECRET=secret
CORS_ORIGINS=http://localhost:3000
FACE_DETECTION_CONFIDENCE=0.7
HEAD_MOVEMENT_THRESHOLD=30
LOOKING_AWAY_THRESHOLD=45
VIOLATION_COOLDOWN_SECONDS=5
```

**Frontend (.env.local)**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

## 🎓 Usage Guide

### Creating an Exam (Admin)
```bash
# Via API (Swagger UI: http://localhost:8000/docs)
POST /api/exams
{
  "title": "Midterm Exam",
  "duration_minutes": 60,
  "settings": {
    "enable_face_detection": true,
    "max_violations_allowed": 10
  }
}
```

### Taking an Exam (Student)
1. Login to account
2. Navigate to dashboard
3. Click "Start Exam"
4. Grant webcam permissions
5. Read instructions
6. Click "I Understand - Start Exam"
7. Complete exam while being monitored

### Reviewing Violations (Admin)
1. Login as admin
2. View violations list
3. Click "Review" on a violation
4. Examine evidence screenshots
5. Check student and exam info
6. Make decision: Confirm/Dismiss/Review

## 🚧 Future Enhancements

### Planned Features
- [ ] Eye tracking with gaze estimation
- [ ] Audio monitoring
- [ ] Screen sharing analysis
- [ ] Multi-language support
- [ ] Mobile app (React Native)
- [ ] Real-time alerts (WebSocket)
- [ ] ML-based anomaly detection
- [ ] Automated report generation
- [ ] Integration with LMS (Canvas, Moodle)
- [ ] Video recording option

### Performance Improvements
- [ ] Redis caching
- [ ] CDN for static files
- [ ] Database query optimization
- [ ] Lazy loading for evidence
- [ ] Background job queue (Celery)

## 📞 Support & Documentation

- **Getting Started**: [GETTING_STARTED.md](GETTING_STARTED.md)
- **Deployment Guide**: [DEPLOYMENT.md](DEPLOYMENT.md)
- **API Documentation**: http://localhost:8000/docs
- **GitHub Repository**: Your repo URL here

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Write tests
5. Submit a pull request

## 📄 License

MIT License - feel free to use for educational or commercial purposes.

## 🙏 Acknowledgments

- MediaPipe for face detection
- OpenCV community
- FastAPI framework
- Next.js team
- MongoDB

---

**ProctorAI** - Making online assessments fair, secure, and transparent through AI-powered proctoring.

Built with ❤️ for education.
