"use client";

import { useState } from 'react';
import ChatInterface from '@/components/chat-interface';
import DynamicChart from '@/components/dynamic-chart';
import StatCard from '@/components/stat-card';
import { Database, TrendingUp, Search, Info } from 'lucide-react';

interface QueryResult {
  chart_type?: string;
  data?: any[];
  metadata?: any;
  message?: string;
  status?: string;
}

export default function Home() {
  const [result, setResult] = useState<QueryResult | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  const handleQuery = async (query: string) => {
    setIsLoading(true);
    setResult(null);

    try {
      const response = await fetch('http://localhost:8000/api/query', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: query }),
      });
      const data = await response.json();
      setResult(data);
    } catch (error) {
      setResult({
        status: 'error',
        message: 'Failed to connect to the backend server.',
      });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-zinc-50 dark:bg-zinc-950 text-zinc-900 dark:text-zinc-50 font-sans selection:bg-indigo-500/30">
      {/* Abstract Background Elements */}
      <div className="fixed inset-0 overflow-hidden pointer-events-none z-0">
        <div className="absolute top-[-10%] left-[-10%] w-[40%] h-[40%] rounded-full bg-indigo-500/10 blur-[100px]" />
        <div className="absolute bottom-[-10%] right-[-10%] w-[40%] h-[40%] rounded-full bg-purple-500/10 blur-[100px]" />
      </div>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8 relative z-10 h-screen flex flex-col">
        {/* Header */}
        <header className="flex items-center justify-between py-6 mb-4">
          <div className="flex items-center gap-3">
            <div className="bg-gradient-to-br from-indigo-500 to-purple-600 p-2.5 rounded-xl shadow-lg shadow-indigo-500/20">
              <Database className="text-white" size={24} />
            </div>
            <div>
              <h1 className="text-2xl font-bold tracking-tight">DataLens</h1>
              <p className="text-sm text-zinc-500 dark:text-zinc-400 font-medium">Conversational Dashboard</p>
            </div>
          </div>
          <div className="flex gap-2">
             <div className="px-4 py-2 bg-white/50 dark:bg-zinc-900/50 backdrop-blur border border-zinc-200 dark:border-zinc-800 rounded-full text-sm font-medium flex items-center gap-2 text-zinc-600 dark:text-zinc-300">
               <div className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse" />
               System Online
             </div>
          </div>
        </header>

        {/* Main Layout */}
        <div className="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-8 min-h-0">
          
          {/* Left panel: Chat Component */}
          <div className="lg:col-span-4 flex flex-col min-h-0">
            <ChatInterface onSendMessage={handleQuery} isLoading={isLoading} />
          </div>

          {/* Right panel: Dashboard / Output Component */}
          <div className="lg:col-span-8 flex flex-col min-h-0">
            <div className="flex-1 bg-white/50 dark:bg-zinc-900/50 backdrop-blur-md rounded-2xl border border-zinc-200 dark:border-zinc-800 shadow-xl overflow-hidden shadow-indigo-500/5 flex flex-col">
              
              {/* Output Header */}
              <div className="px-6 py-4 border-b border-zinc-200 dark:border-zinc-800 bg-white/40 dark:bg-zinc-900/40 flex items-center justify-between">
                <h2 className="text-lg font-semibold flex items-center gap-2">
                  <TrendingUp size={20} className="text-indigo-500" />
                  Visual Insights
                </h2>
                {result?.metadata?.generated_sql && result.chart_type !== 'none' && (
                  <button 
                    className="text-xs flex items-center gap-1.5 px-3 py-1.5 bg-zinc-100 dark:bg-zinc-800 rounded-lg text-zinc-600 dark:text-zinc-400 hover:text-zinc-900 dark:hover:text-zinc-100 transition-colors"
                    title={result.metadata.generated_sql}
                  >
                    <Info size={14} />
                    SQL Generated
                  </button>
                )}
              </div>

              {/* Output Body */}
              <div className="flex-1 p-6 flex flex-col relative">
                {!result && !isLoading && (
                  <div className="flex-1 flex flex-col items-center justify-center text-zinc-400 space-y-4">
                    <div className="w-16 h-16 rounded-2xl bg-zinc-100 dark:bg-zinc-800 flex items-center justify-center rotate-3">
                      <Search size={32} className="text-zinc-300 dark:text-zinc-600 -rotate-3" />
                    </div>
                    <p className="font-medium text-zinc-500">Awaiting your question...</p>
                    <div className="flex gap-2 flex-wrap justify-center max-w-sm">
                      {['Total sales last month?', 'Show products by region', 'Revenue trend'].map(s => (
                        <span key={s} className="px-3 py-1 bg-zinc-100 dark:bg-zinc-800 rounded-full text-xs text-zinc-500 border border-zinc-200 dark:border-zinc-700">{s}</span>
                      ))}
                    </div>
                  </div>
                )}

                {isLoading && (
                  <div className="absolute inset-0 z-10 bg-white/30 dark:bg-zinc-900/30 backdrop-blur-sm flex items-center justify-center rounded-b-2xl">
                    <div className="flex flex-col items-center gap-4">
                      <div className="w-12 h-12 border-4 border-indigo-200 dark:border-indigo-900 border-t-indigo-600 rounded-full animate-spin"></div>
                      <p className="text-sm font-medium text-indigo-600 dark:text-indigo-400 animate-pulse">Analyzing & Generating Insight...</p>
                    </div>
                  </div>
                )}

                {result && result.status === 'error' && (
                  <div className="flex-1 flex flex-col items-center justify-center text-red-500 max-w-md mx-auto text-center space-y-4">
                    <div className="w-16 h-16 rounded-full bg-red-100 dark:bg-red-500/10 flex items-center justify-center">
                      <span className="text-2xl">⚠️</span>
                    </div>
                    <div>
                      <h3 className="text-lg font-bold mb-2">Error Processing Query</h3>
                      <p className="text-sm text-red-400">{result.message}</p>
                    </div>
                  </div>
                )}

                {result && result.status === 'success' && result.chart_type === 'kpi' && result.data && (
                  <div className="flex-1 flex items-center justify-center">
                    <div className="max-w-xs w-full">
                      <StatCard 
                        label={Object.keys(result.data[0])[0]} 
                        value={result.data[0][Object.keys(result.data[0])[0]]} 
                      />
                    </div>
                  </div>
                )}

                {result && result.status === 'success' && ['bar', 'pie', 'line', 'table'].includes(result.chart_type!) && result.data && (
                  <div className="w-full h-full min-h-[300px]">
                    <DynamicChart chartType={result.chart_type as any} data={result.data} />
                  </div>
                )}

              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  );
}
