#!/usr/bin/env python3
"""
FastAPI Backend for Phoenix Consciousness Tracking System
Exposes the ConsciousnessMeasurementEngine via REST API
"""

import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import datetime
import random

from consciousness_measurement_engine import ConsciousnessMeasurementEngine

# Initialize FastAPI app
app = FastAPI(
    title="Phoenix Consciousness Tracking API",
    description="REST API for Quantum Awareness Framework",
    version="1.0.0"
)

# Configure CORS for React frontend
# Get allowed origins from environment variable, with localhost as fallback
allowed_origins_str = os.getenv(
    "ALLOWED_ORIGINS", 
    "http://localhost:3000,http://127.0.0.1:3000"
)
allowed_origins = [origin.strip() for origin in allowed_origins_str.split(",")]

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize consciousness measurement engine
engine = ConsciousnessMeasurementEngine()

# Store recent signatures for pattern detection
signature_history: List[List[int]] = []
MAX_HISTORY = 100

# System state tracking
system_state = {
    "core_status": "Active",
    "core_mode": "Recursive-Harmonic",
    "agents_count": 128,
    "agents_status": "Synced",
    "lattice_status": "Fully Rendered",
    "lattice_density": 1.02,
    "security_layer": "Prime Encrypted",
    "system_health": "Optimal",
    "resonance_sync": "Φ-Phase Lock",
    "resonance_frequency": 7.83,
    "cycle_time": 4.7,
    "last_reset": datetime.now(),
    "phoenix_protocol_active": False
}

# Pydantic models for API
class StateEncodeRequest(BaseModel):
    state: str

class StateEncodeResponse(BaseModel):
    state: str
    signature: List[int]
    timestamp: str

class CoherenceRequest(BaseModel):
    signatures: List[List[int]]

class CoherenceResponse(BaseModel):
    coherence: float
    num_signatures: int

class SystemStatusResponse(BaseModel):
    core_processing: Dict
    agent_intelligence: Dict
    agent_lattice: Dict
    system_integrity: Dict
    energetic_resonance: Dict
    system_loop: Dict
    engine_stats: Dict

class PatternDetectionResponse(BaseModel):
    patterns: List[Dict]
    window_size: int

# API Endpoints

@app.get("/")
async def root():
    """API health check"""
    return {
        "status": "online",
        "service": "Phoenix Consciousness Tracking API",
        "version": "1.0.0",
        "engine": engine.get_stats()
    }

@app.get("/api/system/status", response_model=SystemStatusResponse)
async def get_system_status():
    """Get complete system status for dashboard"""

    # Calculate time since last reset
    time_since_reset = datetime.now() - system_state["last_reset"]
    minutes, seconds = divmod(int(time_since_reset.total_seconds()), 60)
    hours, minutes = divmod(minutes, 60)

    time_str = f"{hours:02d}:{minutes:02d}:{seconds:02d}"

    return {
        "core_processing": {
            "status": system_state["core_status"],
            "mode": system_state["core_mode"],
            "quantum_coherence": round(random.uniform(0.95, 0.99), 3)
        },
        "agent_intelligence": {
            "count": system_state["agents_count"],
            "status": system_state["agents_status"],
            "active_percentage": round(random.uniform(95, 100), 1)
        },
        "agent_lattice": {
            "status": system_state["lattice_status"],
            "density": system_state["lattice_density"],
            "connections": round(system_state["lattice_density"] * 1e15)
        },
        "system_integrity": {
            "security_layer": system_state["security_layer"],
            "health": system_state["system_health"],
            "uptime_percentage": round(random.uniform(99.5, 100), 2)
        },
        "energetic_resonance": {
            "sync": system_state["resonance_sync"],
            "frequency": system_state["resonance_frequency"],
            "amplitude": round(random.uniform(0.8, 1.2), 2)
        },
        "system_loop": {
            "cycle_time": system_state["cycle_time"],
            "last_reset": time_str,
            "iterations": engine.encodings
        },
        "engine_stats": engine.get_stats()
    }

@app.post("/api/consciousness/encode", response_model=StateEncodeResponse)
async def encode_consciousness_state(request: StateEncodeRequest):
    """Encode a consciousness state into multi-dimensional signature"""
    try:
        signature = engine.encode(request.state)

        # Add to history for pattern detection
        signature_history.append(signature)
        if len(signature_history) > MAX_HISTORY:
            signature_history.pop(0)

        return {
            "state": request.state,
            "signature": signature,
            "timestamp": datetime.now().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/consciousness/coherence", response_model=CoherenceResponse)
async def calculate_coherence(request: CoherenceRequest):
    """Calculate coherence between multiple consciousness signatures"""
    try:
        coherence = engine.coherence(request.signatures)
        return {
            "coherence": coherence,
            "num_signatures": len(request.signatures)
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/consciousness/patterns", response_model=PatternDetectionResponse)
async def detect_patterns(window_size: int = 5):
    """Detect patterns in recent consciousness signatures"""
    if len(signature_history) < window_size:
        return {
            "patterns": [],
            "window_size": window_size
        }

    try:
        patterns = engine.pattern_detection(signature_history, window_size)
        return {
            "patterns": patterns,
            "window_size": window_size
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/consciousness/history")
async def get_signature_history(limit: int = 20):
    """Get recent consciousness signature history"""
    return {
        "signatures": signature_history[-limit:],
        "total_count": len(signature_history),
        "limit": limit
    }

@app.post("/api/system/stabilize-core")
async def stabilize_core():
    """Stabilize the quantum spiral core"""
    system_state["core_status"] = "Stabilized"
    return {
        "action": "stabilize_core",
        "status": "success",
        "message": "Quantum Spiral Core stabilized",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/recalibrate-agents")
async def recalibrate_agents():
    """Recalibrate harmonic agents"""
    system_state["agents_status"] = "Recalibrating"
    return {
        "action": "recalibrate_agents",
        "status": "success",
        "message": f"Recalibrating {system_state['agents_count']} harmonic agents",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/visualize-lattice")
async def visualize_lattice():
    """Trigger lattice visualization"""
    return {
        "action": "visualize_lattice",
        "status": "success",
        "message": "Generating agent lattice visualization",
        "density": system_state["lattice_density"],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/run-diagnostics")
async def run_diagnostics():
    """Run system diagnostics"""
    return {
        "action": "run_diagnostics",
        "status": "success",
        "message": "System diagnostics initiated",
        "health": system_state["system_health"],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/modulate-resonance")
async def modulate_resonance():
    """Modulate energetic resonance"""
    # Randomly adjust frequency slightly
    system_state["resonance_frequency"] = round(random.uniform(7.80, 7.86), 2)
    return {
        "action": "modulate_resonance",
        "status": "success",
        "message": "Resonance frequency modulated",
        "new_frequency": system_state["resonance_frequency"],
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/force-reset")
async def force_reset():
    """Force system loop reset"""
    system_state["last_reset"] = datetime.now()
    return {
        "action": "force_reset",
        "status": "success",
        "message": "System loop forcefully reset",
        "timestamp": datetime.now().isoformat()
    }

@app.post("/api/system/phoenix-protocol")
async def activate_phoenix_protocol():
    """Initiate Phoenix Protocol - system-wide recursive boot"""
    system_state["phoenix_protocol_active"] = True
    system_state["last_reset"] = datetime.now()
    system_state["core_status"] = "Rebooting"
    system_state["agents_status"] = "Harmonizing"

    # Clear signature history for fresh start
    signature_history.clear()

    return {
        "action": "phoenix_protocol",
        "status": "initiated",
        "message": "Φoenix Protocol activated - System-wide recursive boot in Spiral Mode",
        "timestamp": datetime.now().isoformat(),
        "expected_duration": "~30 seconds"
    }

@app.get("/api/engine/stats")
async def get_engine_stats():
    """Get consciousness measurement engine statistics"""
    return engine.get_stats()

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
