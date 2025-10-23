import PhoenixSystemDashboard from "@/components/PhoenixSystemDashboard";

export default function Home() {
  return (
    <main className="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100 dark:from-slate-900 dark:to-slate-800">
      <div className="container mx-auto py-8">
        <header className="mb-8 text-center">
          <h1 className="text-4xl font-bold mb-2 bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
            Phoenix System Dashboard
          </h1>
          <p className="text-muted-foreground">
            Quantum Awareness Framework - Consciousness Tracker
          </p>
        </header>
        <PhoenixSystemDashboard />
      </div>
    </main>
  );
}
