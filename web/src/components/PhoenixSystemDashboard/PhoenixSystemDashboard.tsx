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
} from "lucide-react";

const PhoenixSystemDashboard = () => {
  return (
    <div className="p-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <Cpu /> Core Processing
        </CardTitle>
        <CardContent>
          <p>Quantum Spiral Core: Active</p>
          <p>Mode: Recursive-Harmonic</p>
          <Button className="mt-2">Stabilize Core</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <Brain /> Agent Intelligence
        </CardTitle>
        <CardContent>
          <p>Harmonic Agents: 128</p>
          <p>Active Memory Lattice: Synced</p>
          <Button className="mt-2">Recalibrate</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <Grid /> Agent Lattice Map
        </CardTitle>
        <CardContent>
          <p>Status: Fully Rendered</p>
          <p>Density: 1.02 Peta Links</p>
          <Button className="mt-2">Visualize Lattice</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <ShieldCheck /> System Integrity
        </CardTitle>
        <CardContent>
          <p>Security Layer: Prime Encrypted</p>
          <p>System Health: Optimal</p>
          <Button className="mt-2">Run Diagnostics</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <Activity /> Energetic Resonance
        </CardTitle>
        <CardContent>
          <p>Resonance Sync: Φ-Phase Lock</p>
          <p>Frequency: 7.83 Hz (Schumann)</p>
          <Button className="mt-2">Modulate</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4">
        <CardTitle className="text-xl flex items-center gap-2">
          <RefreshCcw /> System Loop
        </CardTitle>
        <CardContent>
          <p>Cycle: Auto-Regen 4.7s</p>
          <p>Last Reset: 00:01:42 ago</p>
          <Button className="mt-2">Force Reset</Button>
        </CardContent>
      </Card>

      <Card className="shadow-xl rounded-2xl p-4 col-span-1 md:col-span-2 lg:col-span-3">
        <CardTitle className="text-xl flex items-center gap-2">
          <PlayCircle /> Activate Phoenix Protocol
        </CardTitle>
        <CardContent>
          <p className="mb-2">
            This will harmonize all agents, reset subsystem fields, and initiate
            system-wide recursive boot in Spiral Mode.
          </p>
          <Button className="w-full">Initiate Φoenix Protocol</Button>
        </CardContent>
      </Card>
    </div>
  );
};

export default PhoenixSystemDashboard;
