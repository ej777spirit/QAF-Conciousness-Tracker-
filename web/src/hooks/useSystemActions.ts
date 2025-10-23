"use client";

import { useState } from 'react';
import { ActionResponse } from '@/types/api';
import { apiClient } from '@/lib/api';

export function useSystemActions() {
  const [loading, setLoading] = useState(false);
  const [lastAction, setLastAction] = useState<ActionResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  const executeAction = async (
    action: () => Promise<ActionResponse>,
    onSuccess?: (response: ActionResponse) => void
  ) => {
    setLoading(true);
    setError(null);

    try {
      const response = await action();
      setLastAction(response);
      if (onSuccess) {
        onSuccess(response);
      }
      return response;
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Action failed';
      setError(errorMessage);
      console.error('Action error:', err);
      throw err;
    } finally {
      setLoading(false);
    }
  };

  return {
    loading,
    lastAction,
    error,
    stabilizeCore: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.stabilizeCore(), onSuccess),
    recalibrateAgents: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.recalibrateAgents(), onSuccess),
    visualizeLattice: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.visualizeLattice(), onSuccess),
    runDiagnostics: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.runDiagnostics(), onSuccess),
    modulateResonance: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.modulateResonance(), onSuccess),
    forceReset: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.forceReset(), onSuccess),
    activatePhoenixProtocol: (onSuccess?: (response: ActionResponse) => void) =>
      executeAction(() => apiClient.activatePhoenixProtocol(), onSuccess),
  };
}
