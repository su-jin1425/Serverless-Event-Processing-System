import React from 'react';

export default function Dashboard() {
  return (
    <div className="space-y-6">
      <div className="flex justify-between items-center">
        <h2 className="text-3xl font-bold tracking-tight">System Overview</h2>
        <div className="flex space-x-2">
          <span className="px-3 py-1 rounded-full bg-emerald-500/10 text-emerald-400 text-xs font-semibold border border-emerald-500/20 flex items-center gap-2">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            System Operational
          </span>
        </div>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          { title: "Active Workflows", value: "1,204", change: "+12%", trend: "up" },
          { title: "Processing Latency", value: "45ms", change: "-5ms", trend: "down" },
          { title: "DLQ Depth", value: "3", change: "-2", trend: "down" },
          { title: "Event Throughput", value: "1.2k/s", change: "+150", trend: "up" }
        ].map((metric, i) => (
          <div key={i} className="p-5 rounded-xl bg-slate-800/40 border border-slate-700/50 backdrop-blur-sm">
            <div className="text-sm font-medium text-slate-400">{metric.title}</div>
            <div className="mt-2 flex items-baseline gap-2">
              <span className="text-3xl font-bold text-white">{metric.value}</span>
              <span className={`text-sm font-semibold ${metric.trend === 'up' ? 'text-emerald-400' : 'text-blue-400'}`}>
                {metric.change}
              </span>
            </div>
          </div>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="col-span-2 p-6 rounded-xl bg-slate-800/40 border border-slate-700/50">
          <h3 className="text-lg font-semibold mb-4">Throughput (Last 24h)</h3>
          <div className="h-64 flex items-end gap-2 text-transparent">
            {/* Placeholder for actual chart */}
            {Array.from({length: 24}).map((_, i) => (
              <div key={i} className="flex-1 bg-gradient-to-t from-blue-600/50 to-cyan-400 rounded-t-sm" style={{height: `${Math.random() * 60 + 20}%`}}></div>
            ))}
          </div>
        </div>
        
        <div className="p-6 rounded-xl bg-slate-800/40 border border-slate-700/50 overflow-hidden flex flex-col">
          <h3 className="text-lg font-semibold mb-4">Recent Events</h3>
          <div className="flex-1 space-y-4 overflow-y-auto pr-2">
            {[1,2,3,4,5].map(i => (
              <div key={i} className="flex flex-col gap-1 p-3 rounded-lg bg-slate-900/50 border border-slate-800">
                <div className="flex justify-between">
                  <span className="text-sm font-medium text-blue-400">OrderProcessed</span>
                  <span className="text-xs text-slate-500">Just now</span>
                </div>
                <div className="text-xs text-slate-400 font-mono">id: evt_{Math.random().toString(36).substr(2, 9)}</div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
