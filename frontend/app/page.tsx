export default function Home() {
  return (
    <div className="flex flex-col items-center justify-center h-[70vh] space-y-8 animate-in fade-in zoom-in duration-700">
      <div className="space-y-4 text-center">
        <h2 className="text-5xl md:text-6xl font-extrabold tracking-tight">
          Enterprise Event Intelligence
        </h2>
        <p className="text-xl text-slate-400 max-w-2xl mx-auto">
          Process, route, and analyze over 50K+ asynchronous events in real-time with our serverless orchestration platform.
        </p>
      </div>
      
      <div className="flex gap-4">
        <a href="/dashboard" className="px-6 py-3 rounded-lg bg-blue-600 hover:bg-blue-500 text-white font-semibold transition-all shadow-[0_0_20px_-5px_rgba(37,99,235,0.5)]">
          Open Dashboard
        </a>
        <a href="/docs" className="px-6 py-3 rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-700 text-white font-semibold transition-all">
          View Architecture
        </a>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-12 w-full max-w-4xl">
        {[
          { metric: "50K+", label: "Events Processed", color: "from-blue-500 to-cyan-500" },
          { metric: "-35%", label: "Operational Overhead", color: "from-emerald-500 to-teal-500" },
          { metric: "99.9%", label: "Uptime Guaranteed", color: "from-purple-500 to-indigo-500" },
        ].map((stat, i) => (
          <div key={i} className="p-6 rounded-2xl bg-slate-800/50 border border-slate-700/50 backdrop-blur-sm text-center transform transition-transform hover:scale-105">
            <div className={`text-4xl font-black bg-clip-text text-transparent bg-gradient-to-r ${stat.color}`}>
              {stat.metric}
            </div>
            <div className="text-slate-400 mt-2 font-medium">{stat.label}</div>
          </div>
        ))}
      </div>
    </div>
  );
}
