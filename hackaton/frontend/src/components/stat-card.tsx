import React from 'react';

interface StatCardProps {
  label: string;
  value: string | number;
}

export default function StatCard({ label, value }: StatCardProps) {
  return (
    <div className="flex flex-col items-center justify-center p-8 bg-white/50 dark:bg-zinc-900/50 backdrop-blur-md rounded-2xl border border-zinc-200 dark:border-zinc-800 shadow-xl w-full h-full min-h-[250px] shadow-indigo-500/5 transition-transform hover:scale-[1.02] duration-300">
      <h3 className="text-zinc-500 dark:text-zinc-400 text-lg font-medium tracking-wide uppercase mb-2">
        {label.replace(/_/g, ' ')}
      </h3>
      <p className="text-5xl font-extrabold text-transparent bg-clip-text bg-gradient-to-br from-indigo-500 to-purple-600">
        {typeof value === 'number' && !Number.isInteger(value) ? value.toFixed(2) : value}
      </p>
    </div>
  );
}
