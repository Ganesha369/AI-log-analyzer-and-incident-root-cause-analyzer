import React from 'react';

export default function App() {
  return (
    <div className="min-h-screen bg-zinc-950 text-white p-8">
      <h1 className="text-2xl font-bold text-blue-500">LOOMIN DASHBOARD</h1>
      <p className="text-zinc-400 mt-2">Autonomous AIOps Platform Active</p>
      <div className="mt-8 p-6 bg-zinc-900 border border-zinc-800 rounded-xl">
        <h2 className="text-sm font-semibold mb-4">Live Incident Feed</h2>
        <div className="text-xs font-mono text-red-400">CRITICAL: Database connection timeout detected.</div>
      </div>
    </div>
  );
}
