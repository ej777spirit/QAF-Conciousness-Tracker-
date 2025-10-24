import { SystemStatus, ActionResponse, StateEncodeRequest, StateEncodeResponse, Pattern } from '@/types/api';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

// Warn if using localhost in production
if (typeof window !== 'undefined' && 
    API_BASE_URL.includes('localhost') && 
    window.location.hostname !== 'localhost') {
  console.warn(
    '⚠️ API is configured to use localhost but app is running in production. ' +
    'Please set NEXT_PUBLIC_API_URL environment variable to your backend URL.'
  );
}

class APIClient {
  private baseURL: string;

  constructor(baseURL: string = API_BASE_URL) {
    this.baseURL = baseURL;
    if (typeof window !== 'undefined') {
      console.log(`🔗 API Client initialized with base URL: ${this.baseURL}`);
    }
  }

  private async request<T>(endpoint: string, options?: RequestInit): Promise<T> {
    const url = `${this.baseURL}${endpoint}`;

    try {
      const response = await fetch(url, {
        ...options,
        headers: {
          'Content-Type': 'application/json',
          ...options?.headers,
        },
      });

      if (!response.ok) {
        throw new Error(`API Error: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error(`API request failed for ${endpoint}:`, error);
      throw error;
    }
  }

  // System Status
  async getSystemStatus(): Promise<SystemStatus> {
    return this.request<SystemStatus>('/api/system/status');
  }

  // System Actions
  async stabilizeCore(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/stabilize-core', {
      method: 'POST',
    });
  }

  async recalibrateAgents(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/recalibrate-agents', {
      method: 'POST',
    });
  }

  async visualizeLattice(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/visualize-lattice', {
      method: 'POST',
    });
  }

  async runDiagnostics(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/run-diagnostics', {
      method: 'POST',
    });
  }

  async modulateResonance(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/modulate-resonance', {
      method: 'POST',
    });
  }

  async forceReset(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/force-reset', {
      method: 'POST',
    });
  }

  async activatePhoenixProtocol(): Promise<ActionResponse> {
    return this.request<ActionResponse>('/api/system/phoenix-protocol', {
      method: 'POST',
    });
  }

  // Consciousness Operations
  async encodeState(state: string): Promise<StateEncodeResponse> {
    return this.request<StateEncodeResponse>('/api/consciousness/encode', {
      method: 'POST',
      body: JSON.stringify({ state }),
    });
  }

  async getPatterns(windowSize: number = 5): Promise<{ patterns: Pattern[]; window_size: number }> {
    return this.request(`/api/consciousness/patterns?window_size=${windowSize}`);
  }

  async getEngineStats() {
    return this.request('/api/engine/stats');
  }
}

export const apiClient = new APIClient();
