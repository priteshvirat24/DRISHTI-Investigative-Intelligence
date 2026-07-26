"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { 
  ShieldAlert, 
  Activity, 
  Network, 
  Lightbulb, 
  FolderKanban, 
  Bot, 
  Search, 
  MapPin, 
  Clock 
} from "lucide-react";

const NAV_ITEMS = [
  { name: "Briefing Feed", href: "/", icon: Activity },
  { name: "Hypothesis Center", href: "/hypotheses", icon: Lightbulb },
  { name: "Evidence Graph", href: "/graph", icon: Network },
  { name: "Case Explorer", href: "/cases", icon: FolderKanban },
  { name: "Officer Copilot", href: "/copilot", icon: Bot },
];

export default function Sidebar() {
  const pathname = usePathname();

  return (
    <aside className="w-64 bg-surface border-r border-border flex flex-col h-screen select-none">
      {/* Brand Header */}
      <div className="p-4 border-b border-border flex items-center justify-between">
        <div className="flex items-center gap-3">
          <div className="w-9 h-9 rounded bg-accent/20 border border-accent/40 flex items-center justify-center text-accent font-bold shadow-sm">
            <ShieldAlert className="w-5 h-5" />
          </div>
          <div>
            <h1 className="font-extrabold text-sm tracking-wider text-textPrimary uppercase">DRISHTI</h1>
            <p className="text-[10px] text-textSecondary font-mono">KARNATAKA POLICE OS</p>
          </div>
        </div>
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-3 space-y-1 overflow-y-auto">
        <div className="px-3 py-1 text-[11px] font-semibold text-textSecondary uppercase tracking-wider font-mono">
          Intelligence Engines
        </div>
        {NAV_ITEMS.map((item) => {
          const Icon = item.icon;
          const isActive = pathname === item.href;
          return (
            <Link
              key={item.href}
              href={item.href}
              className={`flex items-center gap-3 px-3 py-2.5 rounded-md text-xs font-medium transition-all ${
                isActive
                  ? "bg-accent/15 text-accent border border-accent/30 font-semibold"
                  : "text-textSecondary hover:text-textPrimary hover:bg-surfaceElevated"
              }`}
            >
              <Icon className={`w-4 h-4 ${isActive ? "text-accent" : "text-textSecondary"}`} />
              <span>{item.name}</span>
            </Link>
          );
        })}
      </nav>

      {/* System Status Footer */}
      <div className="p-3 border-t border-border bg-surface/50 text-[11px] font-mono text-textSecondary space-y-1.5">
        <div className="flex items-center justify-between">
          <span className="flex items-center gap-1.5">
            <span className="w-2 h-2 rounded-full bg-emerald-500 animate-pulse"></span>
            PIPELINE ONLINE
          </span>
          <span className="text-[10px] text-accent">v0.1.0</span>
        </div>
        <div className="text-[10px] text-textSecondary/70 truncate">
          DISTRICT: BENGALURU URBAN
        </div>
      </div>
    </aside>
  );
}
