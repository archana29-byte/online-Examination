#!/bin/bash

echo "========================================"
echo "ProctorAI - Setup Script (Linux/Mac)"
echo "========================================"
echo ""

echo "[1/4] Setting up Backend..."
cd backend
echo "Creating virtual environment..."
python3 -m venv venv
source venv/bin/activate
echo "Installing Python dependencies..."
pip install --upgrade pip
pip install -r requirements.txt
echo "Backend setup complete!"
cd ..

echo ""
echo "[2/4] Setting up Frontend..."
cd frontend
echo "Installing Node dependencies..."
npm install
echo "Frontend setup complete!"
cd ..

echo ""
echo "[3/4] Setting up environment files..."
if [ ! -f backend/.env ]; then
    cp backend/.env.example backend/.env
    echo "Created backend/.env"
fi
if [ ! -f frontend/.env.local ]; then
    cp frontend/.env.example frontend/.env.local
    echo "Created frontend/.env.local"
fi

echo ""
echo "[4/4] Setup complete!"
echo ""
echo "========================================"
echo "Next Steps:"
echo "========================================"
echo ""
echo "Option 1 - Using Docker (Recommended):"
echo "  docker-compose up --build"
echo ""
echo "Option 2 - Manual Start:"
echo "  Backend:  cd backend && source venv/bin/activate && uvicorn app.main:app --reload"
echo "  Frontend: cd frontend && npm run dev"
echo ""
echo "Access the application at:"
echo "  Frontend: http://localhost:3000"
echo "  Backend:  http://localhost:8000"
echo "  API Docs: http://localhost:8000/docs"
echo ""
