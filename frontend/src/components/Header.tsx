"use client";

import { Search, UserCheck, Bell, Shield } from "lucide-react";

export default function Header() {
  return (
    <header className="h-14 border-b border-border bg-surface px-6 flex items-center justify-between select-none">
      {/* Quick Search */}
      <div className="flex items-center gap-2 w-96 bg-surfaceElevated border border-border px-3 py-1.5 rounded-md text-xs text-textSecondary">
        <Search className="w-4 h-4 text-textSecondary" />
        <input
          type="text"
          placeholder="Search entities, FIRs, suspects, vehicle numbers (Cmd + K)..."
          className="bg-transparent border-none outline-none text-textPrimary placeholder:text-textSecondary/60 w-full text-xs"
        />
        <kbd className="hidden sm:inline-block px-1.5 py-0.5 text-[10px] font-mono bg-border rounded text-textSecondary">
          ⌘K
        </kbd>
      </div>

      {/* Right Controls */}
      <div className="flex items-center gap-4">
        <button className="relative p-2 text-textSecondary hover:text-textPrimary rounded-md hover:bg-surfaceElevated">
          <Bell className="w-4 h-4" />
          <span className="absolute top-1.5 right-1.5 w-2 h-2 rounded-full bg-accent"></span>
        </button>

        <div className="h-4 w-px bg-border"></div>

        <div className="flex items-center gap-2.5">
          <div className="w-7 h-7 rounded-full bg-accent/20 border border-accent/40 flex items-center justify-center text-accent text-xs font-bold">
            KS
          </div>
          <div className="text-left">
            <div className="text-xs font-semibold text-textPrimary leading-none">Officer K. Sharma</div>
            <div className="text-[10px] font-mono text-textSecondary leading-tight">INSPECTOR • BLR URBAN</div>
          </div>
        </div>
      </div>
    </header>
  );
}
