"use client";

import React from "react";
import {
  Card,
  CardContent,
  CardTitle,
} from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import {
  Cpu,
  ShieldCheck,
  Activity,
  RefreshCcw,
  PlayCircle,
  Brain,
  Grid,
  Loader2,
  AlertCircle,
} from "lucide-react";
import { useSystemStatus } from "@/hooks/useSystemStatus";
import { useSystemActions } from "@/hooks/useSystemActions";

const PhoenixSystemDashboard = () => {
  const { status, loading, error, refetch } = useSystemStatus(5000);
  const actions = useSystemActions();

  if (loading && !status) {
    return (
      <div className="flex items-center justify-center p-12">
        <Loader2 className="h-12 w-12 animate-spin text-primary" />
        <span className="ml-4 text-xl">Initializing Phoenix System...</span>
      </div>
    );
  }

  if (error) {
    return (
      <div className="flex items-center justify-center p-12">
        <AlertCircle className="h-12 w-12 text-destructive" />
        <div className="ml-4">
          <h2 className="text-xl font-semibold">Connection Error</h2>
          <p className="text-muted-foreground">{error}</p>
          <p className="text-sm text-muted-foreground mt-2">
            Make sure the API server is running on http://localhost:8000
          </p>
          <Button onClick={refetch} className="mt-4">
            Retry Connection
          </Button>
        </div>
      </div>
    );
  }

  if (!status) return null;

  const handleAction = async (
    action: () => Promise<any>,
    successMessage: string
  ) => {
    try {
      await action();
      // Refetch status after action
      setTimeout(refetch, 500);
    } catch (err) {
      console.error('Action failed:', err);
    }
  };

  return (
    <div className="p-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      {/* Core Processing */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <Cpu className="text-blue-500" /> Core Processing
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Quantum Spiral Core:</span>
              <span className="font-semibold">{status.core_processing.status}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Mode:</span>
              <span className="font-semibold">{status.core_processing.mode}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Coherence:</span>
              <span className="font-semibold">{(status.core_processing.quantum_coherence * 100).toFixed(1)}%</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.stabilizeCore, 'Core stabilized')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Stabilize Core'}
          </Button>
        </CardContent>
      </Card>

      {/* Agent Intelligence */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <Brain className="text-purple-500" /> Agent Intelligence
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Harmonic Agents:</span>
              <span className="font-semibold">{status.agent_intelligence.count}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Memory Lattice:</span>
              <span className="font-semibold">{status.agent_intelligence.status}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Active:</span>
              <span className="font-semibold">{status.agent_intelligence.active_percentage}%</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.recalibrateAgents, 'Agents recalibrated')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Recalibrate'}
          </Button>
        </CardContent>
      </Card>

      {/* Agent Lattice Map */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <Grid className="text-green-500" /> Agent Lattice Map
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Status:</span>
              <span className="font-semibold">{status.agent_lattice.status}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Density:</span>
              <span className="font-semibold">{status.agent_lattice.density} PL</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Connections:</span>
              <span className="font-semibold">{(status.agent_lattice.connections / 1e15).toFixed(2)}P</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.visualizeLattice, 'Lattice visualized')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Visualize Lattice'}
          </Button>
        </CardContent>
      </Card>

      {/* System Integrity */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <ShieldCheck className="text-emerald-500" /> System Integrity
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Security Layer:</span>
              <span className="font-semibold">{status.system_integrity.security_layer}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">System Health:</span>
              <span className="font-semibold">{status.system_integrity.health}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Uptime:</span>
              <span className="font-semibold">{status.system_integrity.uptime_percentage}%</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.runDiagnostics, 'Diagnostics complete')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Run Diagnostics'}
          </Button>
        </CardContent>
      </Card>

      {/* Energetic Resonance */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <Activity className="text-orange-500" /> Energetic Resonance
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Resonance Sync:</span>
              <span className="font-semibold">{status.energetic_resonance.sync}</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Frequency:</span>
              <span className="font-semibold">{status.energetic_resonance.frequency} Hz</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Amplitude:</span>
              <span className="font-semibold">{status.energetic_resonance.amplitude}</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.modulateResonance, 'Resonance modulated')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Modulate'}
          </Button>
        </CardContent>
      </Card>

      {/* System Loop */}
      <Card className="shadow-xl rounded-2xl p-4 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <RefreshCcw className="text-cyan-500" /> System Loop
        </CardTitle>
        <CardContent>
          <div className="space-y-2 text-sm">
            <p className="flex justify-between">
              <span className="text-muted-foreground">Cycle Time:</span>
              <span className="font-semibold">{status.system_loop.cycle_time}s</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Last Reset:</span>
              <span className="font-semibold">{status.system_loop.last_reset} ago</span>
            </p>
            <p className="flex justify-between">
              <span className="text-muted-foreground">Iterations:</span>
              <span className="font-semibold">{status.system_loop.iterations.toLocaleString()}</span>
            </p>
          </div>
          <Button
            className="mt-4 w-full"
            onClick={() => handleAction(actions.forceReset, 'System reset')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Force Reset'}
          </Button>
        </CardContent>
      </Card>

      {/* Phoenix Protocol */}
      <Card className="shadow-xl rounded-2xl p-4 col-span-1 md:col-span-2 lg:col-span-3 bg-gradient-to-r from-purple-50 to-blue-50 dark:from-purple-950/20 dark:to-blue-950/20 hover:shadow-2xl transition-shadow">
        <CardTitle className="text-xl flex items-center gap-2 mb-4">
          <PlayCircle className="text-purple-600" /> Activate Phoenix Protocol
        </CardTitle>
        <CardContent>
          <p className="mb-4 text-sm text-muted-foreground">
            This will harmonize all agents, reset subsystem fields, and initiate
            system-wide recursive boot in Spiral Mode.
          </p>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4 text-xs">
            <div className="bg-background/50 p-3 rounded-lg">
              <p className="text-muted-foreground">Engine Scale</p>
              <p className="font-semibold">{status.engine_stats.scale}</p>
            </div>
            <div className="bg-background/50 p-3 rounded-lg">
              <p className="text-muted-foreground">Dimensions</p>
              <p className="font-semibold">{status.engine_stats.dimensions}</p>
            </div>
            <div className="bg-background/50 p-3 rounded-lg">
              <p className="text-muted-foreground">Capacity</p>
              <p className="font-semibold">{status.engine_stats.capacity_scientific}</p>
            </div>
            <div className="bg-background/50 p-3 rounded-lg">
              <p className="text-muted-foreground">Operations/sec</p>
              <p className="font-semibold">{status.engine_stats.ops_per_sec}</p>
            </div>
          </div>
          <Button
            className="w-full bg-gradient-to-r from-purple-600 to-blue-600 hover:from-purple-700 hover:to-blue-700"
            onClick={() => handleAction(actions.activatePhoenixProtocol, 'Phoenix Protocol initiated')}
            disabled={actions.loading}
          >
            {actions.loading ? <Loader2 className="h-4 w-4 animate-spin" /> : 'Initiate Φoenix Protocol'}
          </Button>
        </CardContent>
      </Card>
    </div>
  );
};

export default PhoenixSystemDashboard;
