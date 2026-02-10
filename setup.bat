@echo off
echo ========================================
echo ProctorAI - Setup Script (Windows)
echo ========================================
echo.

echo [1/4] Setting up Backend...
cd backend
echo Creating virtual environment...
python -m venv venv
call venv\Scripts\activate.bat
echo Installing Python dependencies...
pip install --upgrade pip
pip install -r requirements.txt
echo Backend setup complete!
cd ..

echo.
echo [2/4] Setting up Frontend...
cd frontend
echo Installing Node dependencies...
call npm install
echo Frontend setup complete!
cd ..

echo.
echo [3/4] Setting up environment files...
if not exist backend\.env (
    copy backend\.env.example backend\.env
    echo Created backend\.env
)
if not exist frontend\.env.local (
    copy frontend\.env.example frontend\.env.local
    echo Created frontend\.env.local
)

echo.
echo [4/4] Setup complete!
echo.
echo ========================================
echo Next Steps:
echo ========================================
echo.
echo Option 1 - Using Docker (Recommended):
echo   docker-compose up --build
echo.
echo Option 2 - Manual Start:
echo   Backend:  cd backend ^&^& venv\Scripts\activate ^&^& uvicorn app.main:app --reload
echo   Frontend: cd frontend ^&^& npm run dev
echo.
echo Access the application at:
echo   Frontend: http://localhost:3000
echo   Backend:  http://localhost:8000
echo   API Docs: http://localhost:8000/docs
echo.
pause
