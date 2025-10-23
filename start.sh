#!/bin/bash
# Phoenix System Startup Script

echo "🔥 Starting Phoenix Consciousness Tracking System..."
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8+ first."
    exit 1
fi

# Check if Node.js is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed. Please install Node.js 18+ first."
    exit 1
fi

# Start the API server in the background
echo "🚀 Starting FastAPI backend..."
cd api
if [ ! -d "venv" ]; then
    echo "   Creating Python virtual environment..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install -q -r requirements.txt
python main.py &
API_PID=$!
echo "   ✓ API server started (PID: $API_PID)"
cd ..

# Wait for API to be ready
echo "   Waiting for API to be ready..."
for i in {1..10}; do
    if curl -s http://localhost:8000/ > /dev/null; then
        echo "   ✓ API is ready!"
        break
    fi
    sleep 1
done

# Start the Next.js development server
echo "🌐 Starting Next.js frontend..."
cd web
if [ ! -d "node_modules" ]; then
    echo "   Installing dependencies..."
    npm install
fi

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🔥 Phoenix System Online!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "   Frontend: http://localhost:3000"
echo "   API:      http://localhost:8000"
echo "   API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

npm run dev

# Cleanup on exit
trap "kill $API_PID 2>/dev/null" EXIT
