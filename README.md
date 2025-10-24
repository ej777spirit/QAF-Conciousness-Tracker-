# QAF-Consciousness-Tracker

🔥 **Phoenix System** - Quantum Awareness Framework

A consciousness tracking and measurement system combining advanced mathematical modeling with an intuitive web interface.

![Project Status](https://img.shields.io/badge/status-active-success)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![Next.js](https://img.shields.io/badge/next.js-14-black)
![TypeScript](https://img.shields.io/badge/typescript-5.0+-blue)

## 🌟 Overview

This project implements a complete consciousness measurement and tracking system with three integrated components:

### 1. 🧮 Consciousness Measurement Engine (Python)

A mathematical engine using Chinese Remainder Theorem with prime-based signatures for encoding consciousness states.

**Key Features:**
- Multi-dimensional prime-based state encoding
- Coherence measurement between states
- Pattern detection in consciousness signature sequences
- High performance: **1.5M ops/sec** with **10^68 unique states** capacity
- Peta-4 scale: 10 primes in 7.5M-10M range

**File:** `consciousness_measurement_engine.py`

### 2. 🚀 FastAPI Backend (Python)

REST API exposing the consciousness engine with real-time system monitoring.

**Key Features:**
- System status monitoring (core, agents, lattice, integrity)
- Interactive system controls (stabilize, recalibrate, reset)
- Consciousness state encoding API
- Pattern detection endpoints
- CORS enabled for frontend integration

**Location:** `api/` directory

### 3. 💎 Phoenix Dashboard (Next.js + React)

Beautiful, modern web interface for monitoring and controlling the system.

**Key Features:**
- 📊 Real-time system metrics dashboard
- 🎛️ Interactive controls for all system operations
- 🔄 Auto-refresh every 5 seconds
- 🎨 Responsive design with Tailwind CSS
- 🌓 Dark mode support
- 📈 Live engine statistics

**Location:** `web/` directory

**Tech Stack:**
- Next.js 14 with App Router
- TypeScript
- Tailwind CSS
- shadcn/ui components
- Lucide React icons

## 🚀 Quick Start

### Option 1: Automated Startup (Recommended)

The easiest way to start the entire system:

```bash
./start.sh
```

This script will:
1. ✅ Check dependencies (Python 3, Node.js)
2. 🔧 Set up Python virtual environment
3. 📦 Install all dependencies
4. 🚀 Start the API server (http://localhost:8000)
5. 🌐 Start the web dashboard (http://localhost:3000)

### Option 2: Manual Startup

#### Step 1: Start the API Server

```bash
cd api

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start server
python main.py
```

API will be available at:
- API: http://localhost:8000
- Interactive Docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

#### Step 2: Start the Web Dashboard

```bash
cd web

# Install dependencies
npm install

# Start development server
npm run dev
```

Dashboard will be available at: http://localhost:3000

## 📁 Project Structure

```
QAF-Consciousness-Tracker/
├── consciousness_measurement_engine.py    # Core engine
├── api/                                   # FastAPI backend
│   ├── main.py                           # API server
│   ├── requirements.txt                  # Python dependencies
│   └── README.md                         # API documentation
├── web/                                   # Next.js frontend
│   ├── src/
│   │   ├── app/                          # Next.js App Router
│   │   │   ├── globals.css              # Global styles
│   │   │   ├── layout.tsx               # Root layout
│   │   │   └── page.tsx                 # Home page
│   │   ├── components/
│   │   │   ├── ui/                      # shadcn/ui components
│   │   │   └── PhoenixSystemDashboard/  # Main dashboard
│   │   ├── hooks/                       # React hooks
│   │   │   ├── useSystemStatus.ts       # System status hook
│   │   │   └── useSystemActions.ts      # System actions hook
│   │   ├── lib/
│   │   │   ├── api.ts                   # API client
│   │   │   └── utils.ts                 # Utilities
│   │   └── types/
│   │       └── api.ts                   # TypeScript types
│   ├── package.json
│   └── README.md                         # Web documentation
├── start.sh                              # Automated startup script
└── README.md                             # This file
```

## 🎯 Dashboard Features

The Phoenix Dashboard provides comprehensive monitoring and control:

### Core Processing
- Quantum Spiral Core status
- Operating mode (Recursive-Harmonic)
- Quantum coherence percentage
- Stabilize core action

### Agent Intelligence
- Harmonic agent count (128 agents)
- Memory lattice sync status
- Active agent percentage
- Recalibration controls

### Agent Lattice Map
- Lattice rendering status
- Connection density (Peta Links)
- Total connections
- Visualization trigger

### System Integrity
- Security layer status (Prime Encrypted)
- Overall system health
- Uptime percentage
- Diagnostic controls

### Energetic Resonance
- Φ-Phase lock status
- Schumann resonance (7.83 Hz)
- Amplitude metrics
- Modulation controls

### System Loop
- Auto-regeneration cycle time
- Time since last reset
- Total iterations
- Force reset control

### Phoenix Protocol
- System-wide recursive boot
- Harmonize all agents
- Reset subsystem fields
- Engine statistics display

## 🌐 Production Deployment

Ready to deploy to production? We've got you covered!

📘 **[View Complete Deployment Guide →](DEPLOYMENT.md)**

### Quick Overview

**Frontend (Vercel):**
- Auto-deploys from GitHub
- Set `NEXT_PUBLIC_API_URL` environment variable
- Zero-config Next.js deployment

**Backend (Railway/Render/Fly.io):**
- Choose your preferred platform
- All configuration files included
- Set `ALLOWED_ORIGINS` environment variable
- Free tier available on all platforms

**See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed step-by-step instructions!**

## 🔧 Configuration

### Environment Variables

**Web (web/.env.local):**
```env
# For local development
NEXT_PUBLIC_API_URL=http://localhost:8000

# For production (set in Vercel dashboard)
NEXT_PUBLIC_API_URL=https://your-backend.railway.app
```

**API (api/.env):**
```env
HOST=0.0.0.0
PORT=8000
DEBUG=true

# For production, add your frontend URL
ALLOWED_ORIGINS=https://your-app.vercel.app
```

Copy `.env.example` files to `.env` and update with your values.

## 🛠️ Development

### API Development

```bash
cd api
source venv/bin/activate
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Frontend Development

```bash
cd web
npm run dev
```

### Build for Production

**Web:**
```bash
cd web
npm run build
npm start
```

**API:**
```bash
cd api
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

## 📊 Performance Metrics

- **Engine Operations:** 1.5M ops/second
- **State Capacity:** 10^68 unique states
- **Memory Footprint:** ~280 bytes
- **Dimensions:** 10 (Peta-4 scale)
- **Prime Range:** 7,500,001 - 9,999,991

## 🔌 API Endpoints

### System Operations
- `GET /api/system/status` - Complete system status
- `POST /api/system/stabilize-core` - Stabilize core
- `POST /api/system/recalibrate-agents` - Recalibrate agents
- `POST /api/system/visualize-lattice` - Visualize lattice
- `POST /api/system/run-diagnostics` - Run diagnostics
- `POST /api/system/modulate-resonance` - Modulate resonance
- `POST /api/system/force-reset` - Force reset
- `POST /api/system/phoenix-protocol` - Activate Phoenix Protocol

### Consciousness Operations
- `POST /api/consciousness/encode` - Encode state
- `POST /api/consciousness/coherence` - Calculate coherence
- `GET /api/consciousness/patterns` - Detect patterns
- `GET /api/consciousness/history` - Get history

See full API documentation at http://localhost:8000/docs

## 🧪 Testing

### Test the Engine

```bash
python consciousness_measurement_engine.py
```

### Test the API

```bash
# Get system status
curl http://localhost:8000/api/system/status

# Encode a state
curl -X POST http://localhost:8000/api/consciousness/encode \
  -H "Content-Type: application/json" \
  -d '{"state": "meditative awareness"}'
```

## 📚 Documentation

- [API Documentation](api/README.md)
- [Web Dashboard Documentation](web/README.md)
- [Interactive API Docs](http://localhost:8000/docs) (when server is running)

## 🛣️ Roadmap

- [x] Core consciousness measurement engine
- [x] FastAPI REST API backend
- [x] Phoenix System Dashboard
- [x] Real-time system monitoring
- [x] Interactive system controls
- [ ] Historical data persistence (SQLite/PostgreSQL)
- [ ] Advanced visualizations (D3.js/Three.js)
- [ ] WebSocket support for live updates
- [ ] Multi-user support with authentication
- [ ] Consciousness pattern analytics
- [ ] Export/import functionality
- [ ] Mobile-responsive enhancements
- [ ] Docker containerization

## 🤝 Contributing

This is a research project exploring consciousness measurement through mathematical modeling. Contributions, suggestions, and discussions are welcome!

## 📄 License

Part of the Quantum Awareness Framework project.

---

**Built with:** Python • FastAPI • Next.js • TypeScript • React • Tailwind CSS

**Powered by:** Chinese Remainder Theorem • Prime Number Theory • Quantum Coherence Modeling
