"use client";

import { FolderKanban, Search, Filter, Plus, ArrowUpRight } from "lucide-react";

export default function CasesPage() {
  const cases = [
    {
      id: "c1",
      number: "CASE/2024/BLR-102",
      title: "Commercial Jewelry Theft — Koramangala 4th Block",
      district: "Bengaluru Urban",
      status: "ACTIVE",
      priority: "HIGH",
      date: "2024-07-24",
      suspects: 2,
    },
    {
      id: "c2",
      number: "CASE/2024/MYS-88",
      title: "Nighttime Lock Snapping Burglary — Devaraja Market",
      district: "Mysuru",
      status: "UNDER_INVESTIGATION",
      priority: "HIGH",
      date: "2024-07-20",
      suspects: 1,
    },
    {
      id: "c3",
      number: "CASE/2024/HSN-402",
      title: "ATM Gas-Cutting Attempt — Hassan Highway",
      district: "Hassan",
      status: "OPEN",
      priority: "CRITICAL",
      date: "2024-07-18",
      suspects: 3,
    },
  ];

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between border-b border-border pb-4">
        <div>
          <h1 className="text-xl font-bold text-textPrimary flex items-center gap-2">
            <FolderKanban className="w-5 h-5 text-accent" />
            Case Explorer
          </h1>
          <p className="text-xs text-textSecondary mt-1">
            Search, filter, and inspect state-wide crime cases and their linked intelligence graphs.
          </p>
        </div>
        <button className="px-4 py-2 bg-accent hover:bg-accentHover text-white text-xs font-semibold rounded-lg flex items-center gap-2 shadow">
          <Plus className="w-4 h-4" /> Register New Case / FIR
        </button>
      </div>

      {/* Case Table */}
      <div className="bg-surface border border-border rounded-xl overflow-hidden shadow-md">
        <table className="w-full text-left text-xs font-mono">
          <thead className="bg-surfaceElevated border-b border-border text-textSecondary uppercase text-[10px]">
            <tr>
              <th className="px-4 py-3">Case Number</th>
              <th className="px-4 py-3">Title / Summary</th>
              <th className="px-4 py-3">District</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Priority</th>
              <th className="px-4 py-3">Date Opened</th>
              <th className="px-4 py-3 text-right">Actions</th>
            </tr>
          </thead>
          <tbody className="divide-y divide-border text-textPrimary">
            {cases.map((c) => (
              <tr key={c.id} className="hover:bg-surfaceElevated/50 transition-colors">
                <td className="px-4 py-3.5 font-bold text-accent">{c.number}</td>
                <td className="px-4 py-3.5 font-sans font-medium">{c.title}</td>
                <td className="px-4 py-3.5 text-textSecondary">{c.district}</td>
                <td className="px-4 py-3.5">
                  <span className="px-2 py-0.5 bg-emerald-500/15 text-emerald-400 border border-emerald-500/30 rounded text-[10px]">
                    {c.status}
                  </span>
                </td>
                <td className="px-4 py-3.5">
                  <span className="px-2 py-0.5 bg-rose-500/15 text-rose-400 border border-rose-500/30 rounded text-[10px]">
                    {c.priority}
                  </span>
                </td>
                <td className="px-4 py-3.5 text-textSecondary">{c.date}</td>
                <td className="px-4 py-3.5 text-right">
                  <button className="text-accent hover:underline font-semibold flex items-center gap-1 ml-auto">
                    Inspect <ArrowUpRight className="w-3.5 h-3.5" />
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
