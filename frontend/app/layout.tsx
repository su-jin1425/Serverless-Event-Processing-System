import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "Serverless Event Processing System",
  description: "Enterprise level event-driven processing dashboard",
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html lang="en">
      <body className={`${inter.className} bg-slate-900 text-slate-100 min-h-screen`}>
        <div className="flex flex-col h-screen">
          <header className="bg-slate-800/50 backdrop-blur-md border-b border-slate-700/50 p-4 sticky top-0 z-50">
            <div className="max-w-7xl mx-auto flex items-center justify-between">
              <h1 className="text-xl font-bold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 to-emerald-400">
                Event Processing System
              </h1>
              <nav className="flex space-x-6">
                <a href="/dashboard" className="text-slate-300 hover:text-white transition-colors text-sm font-medium">Dashboard</a>
                <a href="/events" className="text-slate-300 hover:text-white transition-colors text-sm font-medium">Event Stream</a>
                <a href="/analytics" className="text-slate-300 hover:text-white transition-colors text-sm font-medium">Analytics</a>
              </nav>
            </div>
          </header>
          <main className="flex-1 max-w-7xl mx-auto w-full p-4 md:p-8">
            {children}
          </main>
        </div>
      </body>
    </html>
  );
}
