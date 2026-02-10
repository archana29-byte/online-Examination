# 📋 ProctorAI - Complete File Index

## 📂 Project Structure (Complete)

```
ProctorAI/
│
├── 📄 README.md                          # Main documentation
├── 📄 QUICKSTART.md                      # 5-minute quick start guide ⭐
├── 📄 GETTING_STARTED.md                 # Detailed setup instructions
├── 📄 DEPLOYMENT.md                      # Production deployment guide
├── 📄 PROJECT_OVERVIEW.md                # Complete system architecture
├── 📄 .gitignore                         # Git ignore rules
├── 📄 docker-compose.yml                 # Development Docker setup
├── 📄 docker-compose.prod.yml            # Production Docker setup
├── 🔧 setup.bat                          # Windows setup script
├── 🔧 setup.sh                           # Linux/Mac setup script
├── 🔧 start.bat                          # Windows quick start
├── 🔧 start.sh                           # Linux/Mac quick start
│
├── 🐍 backend/                           # FastAPI Backend
│   ├── 📄 requirements.txt               # Python dependencies
│   ├── 📄 Dockerfile                     # Development Docker image
│   ├── 📄 Dockerfile.prod                # Production Docker image
│   ├── 📄 .env.example                   # Environment template
│   ├── 📄 .env                           # Environment config (created)
│   ├── 📄 init-mongo.js                  # MongoDB initialization
│   │
│   └── app/
│       ├── 📄 __init__.py
│       ├── 📄 main.py                    # FastAPI application entry
│       │
│       ├── api/                          # API Endpoints
│       │   ├── 📄 __init__.py
│       │   ├── 📄 auth.py                # Authentication endpoints
│       │   ├── 📄 exams.py               # Exam management endpoints
│       │   ├── 📄 proctoring.py          # Proctoring/monitoring endpoints
│       │   └── 📄 admin.py               # Admin dashboard endpoints
│       │
│       ├── core/                         # Core Configuration
│       │   ├── 📄 __init__.py
│       │   ├── 📄 config.py              # Settings & environment
│       │   ├── 📄 database.py            # MongoDB connection
│       │   └── 📄 security.py            # JWT & password hashing
│       │
│       ├── models/                       # Pydantic Models
│       │   ├── 📄 __init__.py
│       │   ├── 📄 user.py                # User models
│       │   ├── 📄 exam.py                # Exam models
│       │   ├── 📄 session.py             # Exam session models
│       │   ├── 📄 violation.py           # Violation models
│       │   └── 📄 evidence.py            # Evidence models
│       │
│       ├── services/                     # Business Logic
│       │   ├── 📄 __init__.py
│       │   └── ai_detection/             # AI Detection Service
│       │       ├── 📄 __init__.py
│       │       └── 📄 detector.py        # OpenCV + MediaPipe AI
│       │
│       └── utils/                        # Utilities
│           └── 📄 __init__.py
│
├── ⚛️ frontend/                          # Next.js Frontend
│   ├── 📄 package.json                   # Node dependencies
│   ├── 📄 tsconfig.json                  # TypeScript config
│   ├── 📄 tailwind.config.js             # Tailwind CSS config
│   ├── 📄 postcss.config.js              # PostCSS config
│   ├── 📄 next.config.js                 # Next.js config
│   ├── 📄 Dockerfile                     # Development Docker image
│   ├── 📄 Dockerfile.prod                # Production Docker image
│   ├── 📄 .env.example                   # Environment template
│   ├── 📄 .env.local                     # Environment config (created)
│   │
│   └── src/
│       ├── app/                          # Next.js App Router
│       │   ├── 📄 layout.tsx             # Root layout
│       │   ├── 📄 page.tsx               # Home page
│       │   ├── 📄 globals.css            # Global styles
│       │   │
│       │   ├── login/
│       │   │   └── 📄 page.tsx           # Login page
│       │   │
│       │   ├── register/
│       │   │   └── 📄 page.tsx           # Registration page
│       │   │
│       │   ├── dashboard/
│       │   │   └── 📄 page.tsx           # Student dashboard
│       │   │
│       │   ├── exam/
│       │   │   └── [id]/
│       │   │       └── 📄 page.tsx       # Exam taking interface
│       │   │
│       │   └── admin/
│       │       ├── 📄 page.tsx           # Admin dashboard
│       │       └── violations/
│       │           └── [id]/
│       │               └── 📄 page.tsx   # Violation review page
│       │
│       ├── components/                   # React Components
│       │   ├── 📄 WebcamMonitor.tsx      # Webcam AI monitoring
│       │   └── 📄 BrowserMonitor.tsx     # Browser activity tracking
│       │
│       └── lib/                          # Services & Utilities
│           ├── 📄 api.ts                 # Axios API client
│           ├── 📄 auth.ts                # Authentication service
│           ├── 📄 exam.ts                # Exam service
│           ├── 📄 proctoring.ts          # Proctoring service
│           └── 📄 admin.ts               # Admin service
│
└── 📊 Database Collections (MongoDB)
    ├── users                             # User accounts
    ├── exams                             # Exam definitions
    ├── exam_sessions                     # Active/past exam sessions
    ├── violations                        # Detected violations
    └── evidence                          # Screenshot/video evidence
```

---

## 📚 Documentation Files

| File | Purpose | When to Read |
|------|---------|--------------|
| **QUICKSTART.md** ⭐ | 5-minute setup guide | Start here! |
| **README.md** | Project overview & features | First-time users |
| **GETTING_STARTED.md** | Detailed setup instructions | Setting up locally |
| **DEPLOYMENT.md** | Production deployment | Deploying to cloud |
| **PROJECT_OVERVIEW.md** | Complete architecture | Understanding system |

---

## 🔑 Key Files to Know

### Backend Core Files
- **`backend/app/main.py`** - Application entry point, API routing
- **`backend/app/services/ai_detection/detector.py`** - AI video analysis logic
- **`backend/app/core/security.py`** - Authentication & JWT handling
- **`backend/app/api/proctoring.py`** - Proctoring endpoints

### Frontend Core Files
- **`frontend/src/app/exam/[id]/page.tsx`** - Exam taking interface
- **`frontend/src/components/WebcamMonitor.tsx`** - AI video monitoring
- **`frontend/src/components/BrowserMonitor.tsx`** - Browser tracking
- **`frontend/src/app/admin/page.tsx`** - Admin dashboard

### Configuration Files
- **`backend/.env`** - Backend environment variables
- **`frontend/.env.local`** - Frontend environment variables
- **`docker-compose.yml`** - Development Docker config

---

## 🚀 Quick Navigation by Task

### Setting Up the Project
1. Read **QUICKSTART.md**
2. Run `start.bat` (Windows) or `./start.sh` (Linux/Mac)
3. Access http://localhost:3000

### Understanding the Architecture
1. Read **PROJECT_OVERVIEW.md**
2. Check `backend/app/main.py` for API structure
3. Review `frontend/src/app/` for pages

### Customizing AI Detection
1. Edit `backend/app/services/ai_detection/detector.py`
2. Adjust thresholds in `backend/.env`
3. Test with real webcam

### Adding New Features
- **New API Endpoint**: Add to `backend/app/api/`
- **New Page**: Create in `frontend/src/app/`
- **New Component**: Add to `frontend/src/components/`
- **New Model**: Add to `backend/app/models/`

### Deploying to Production
1. Read **DEPLOYMENT.md**
2. Update environment variables
3. Use `docker-compose.prod.yml`

---

## 📦 External Dependencies

### Backend (Python)
- **FastAPI** - Web framework
- **OpenCV** - Computer vision
- **MediaPipe** - Face detection
- **MongoDB/Motor** - Database
- **PyJWT** - Authentication
- **Passlib** - Password hashing

### Frontend (JavaScript/TypeScript)
- **Next.js** - React framework
- **React** - UI library
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **react-webcam** - Camera access

---

## 🔧 Scripts & Commands

### Setup Scripts
```bash
# Windows
setup.bat          # Full setup with dependencies
start.bat          # Quick start with Docker

# Linux/Mac
./setup.sh         # Full setup with dependencies
./start.sh         # Quick start with Docker
```

### Docker Commands
```bash
docker-compose up --build              # Start all services
docker-compose down                    # Stop services
docker-compose down -v                 # Stop and remove data
docker-compose logs -f                 # View logs
docker-compose logs -f backend         # Backend logs only
```

### Manual Start Commands
```bash
# Backend (in backend/)
python -m venv venv
venv\Scripts\activate                  # Windows
source venv/bin/activate               # Linux/Mac
pip install -r requirements.txt
uvicorn app.main:app --reload

# Frontend (in frontend/)
npm install
npm run dev
```

---

## 🎯 Feature Implementation Map

### Where to Find Features

| Feature | Backend File | Frontend File |
|---------|--------------|---------------|
| Face Detection | `services/ai_detection/detector.py` | `components/WebcamMonitor.tsx` |
| Tab Switching | - | `components/BrowserMonitor.tsx` |
| User Login | `api/auth.py` | `app/login/page.tsx` |
| Exam Taking | `api/exams.py` | `app/exam/[id]/page.tsx` |
| Violation Review | `api/admin.py` | `app/admin/violations/[id]/page.tsx` |
| Evidence Storage | `api/proctoring.py` | - |

---

## 🎓 Learning Path

### For Beginners
1. Start with **QUICKSTART.md**
2. Explore the frontend pages
3. Test the proctoring features
4. Check API docs at `/docs`

### For Developers
1. Read **PROJECT_OVERVIEW.md**
2. Study `backend/app/main.py`
3. Review AI detection code
4. Understand database models

### For DevOps
1. Read **DEPLOYMENT.md**
2. Check Docker configs
3. Review nginx setup
4. Plan cloud deployment

---

## 🔍 Finding Specific Code

### Authentication
- Backend: `backend/app/core/security.py`
- Frontend: `frontend/src/lib/auth.ts`

### AI Detection
- Code: `backend/app/services/ai_detection/detector.py`
- Config: `backend/.env` (thresholds)

### Database
- Connection: `backend/app/core/database.py`
- Models: `backend/app/models/*.py`
- Init: `backend/init-mongo.js`

### UI Components
- Pages: `frontend/src/app/*/page.tsx`
- Components: `frontend/src/components/*.tsx`
- Styles: `frontend/src/app/globals.css`

---

## 📊 Project Statistics

- **Total Files**: 80+
- **Backend Files**: 40+
- **Frontend Files**: 35+
- **Documentation Files**: 5
- **Lines of Code**: ~10,000+
- **Languages**: Python, TypeScript, JavaScript, CSS
- **Frameworks**: FastAPI, Next.js, React

---

## 🎉 Ready to Start!

1. **Quick Start**: Run `start.bat` or `./start.sh`
2. **Learn More**: Read `QUICKSTART.md`
3. **Get Help**: Check documentation files above

**ProctorAI is ready to use! 🚀**
