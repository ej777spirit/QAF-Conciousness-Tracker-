export interface SystemStatus {
  core_processing: {
    status: string;
    mode: string;
    quantum_coherence: number;
  };
  agent_intelligence: {
    count: number;
    status: string;
    active_percentage: number;
  };
  agent_lattice: {
    status: string;
    density: number;
    connections: number;
  };
  system_integrity: {
    security_layer: string;
    health: string;
    uptime_percentage: number;
  };
  energetic_resonance: {
    sync: string;
    frequency: number;
    amplitude: number;
  };
  system_loop: {
    cycle_time: number;
    last_reset: string;
    iterations: number;
  };
  engine_stats: {
    scale: string;
    dimensions: number;
    capacity: number;
    capacity_scientific: string;
    prime_range: string;
    encodings: number;
    distances: number;
    ops_per_sec: string;
    memory_bytes: number;
  };
}

export interface ActionResponse {
  action: string;
  status: string;
  message: string;
  timestamp: string;
  [key: string]: any;
}

export interface StateEncodeRequest {
  state: string;
}

export interface StateEncodeResponse {
  state: string;
  signature: number[];
  timestamp: string;
}

export interface Pattern {
  position: number;
  coherence: number;
  trend: number;
  window_size: number;
}
