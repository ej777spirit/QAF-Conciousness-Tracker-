# Phoenix Consciousness Tracking API

FastAPI backend that exposes the Consciousness Measurement Engine via REST API.

## Features

- **System Status Monitoring** - Real-time system health and metrics
- **Consciousness State Encoding** - Encode states into multi-dimensional signatures
- **Coherence Calculations** - Measure coherence between consciousness states
- **Pattern Detection** - Detect patterns in consciousness signature sequences
- **Interactive System Controls** - Execute system operations via API

## Installation

1. Create a virtual environment (recommended):
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Server

### Development Mode

```bash
python main.py
```

Or using uvicorn directly:

```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at:
- API: http://localhost:8000
- Interactive Docs (Swagger): http://localhost:8000/docs
- Alternative Docs (ReDoc): http://localhost:8000/redoc

## API Endpoints

### System Operations

- `GET /api/system/status` - Get complete system status
- `POST /api/system/stabilize-core` - Stabilize quantum spiral core
- `POST /api/system/recalibrate-agents` - Recalibrate harmonic agents
- `POST /api/system/visualize-lattice` - Trigger lattice visualization
- `POST /api/system/run-diagnostics` - Run system diagnostics
- `POST /api/system/modulate-resonance` - Modulate energetic resonance
- `POST /api/system/force-reset` - Force system loop reset
- `POST /api/system/phoenix-protocol` - Activate Phoenix Protocol

### Consciousness Operations

- `POST /api/consciousness/encode` - Encode a consciousness state
- `POST /api/consciousness/coherence` - Calculate coherence
- `GET /api/consciousness/patterns` - Detect patterns in signatures
- `GET /api/consciousness/history` - Get signature history

### Engine Stats

- `GET /api/engine/stats` - Get engine performance statistics

## Example Usage

### Using curl

```bash
# Get system status
curl http://localhost:8000/api/system/status

# Encode a consciousness state
curl -X POST http://localhost:8000/api/consciousness/encode \
  -H "Content-Type: application/json" \
  -d '{"state": "meditative awareness"}'

# Activate Phoenix Protocol
curl -X POST http://localhost:8000/api/system/phoenix-protocol
```

### Using Python

```python
import requests

# Get system status
response = requests.get('http://localhost:8000/api/system/status')
status = response.json()
print(f"Core Status: {status['core_processing']['status']}")

# Encode a state
response = requests.post(
    'http://localhost:8000/api/consciousness/encode',
    json={'state': 'heightened awareness'}
)
signature = response.json()
print(f"Signature: {signature['signature']}")
```

## CORS Configuration

The API is configured to accept requests from:
- http://localhost:3000 (Next.js development server)
- http://127.0.0.1:3000

To add more origins, edit the `allow_origins` list in `main.py`.

## Performance

The consciousness measurement engine provides:
- **1.5M operations/second** encoding speed
- **10^68 unique states** capacity (Peta-4 scale)
- **~280 bytes** memory footprint

## Architecture

The API wraps the `ConsciousnessMeasurementEngine` class from the parent directory, providing:

1. **State Management** - Tracks system state and configuration
2. **Signature History** - Maintains recent signatures for pattern detection
3. **Real-time Metrics** - Calculates live system performance data
4. **Action Handlers** - Processes system control commands

## Development

The API uses:
- **FastAPI** - Modern Python web framework
- **Pydantic** - Data validation and serialization
- **Uvicorn** - ASGI server

## Production Deployment

For production deployment:

```bash
uvicorn main:app --host 0.0.0.0 --port 8000 --workers 4
```

Or use a process manager like systemd or supervisord.

## License

Part of the QAF-Consciousness-Tracker project.
