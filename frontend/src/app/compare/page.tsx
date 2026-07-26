"use client";

import { Activity, MapPin, User, FileText, Check, X } from "lucide-react";

export default function ComparePage() {
  const caseA = {
    id: "FIR/2026/102",
    title: "Burglary at Jayanagar 4th Block",
    dna: {
      mo: "Window removal",
      target: "Residential",
      time: "Night (02:00-04:00)"
    },
    suspects: ["Unknown"],
    vehicles: ["KA01-XYZ-1234 (White SUV)"]
  };

  const caseB = {
    id: "FIR/2026/103",
    title: "Burglary at JP Nagar 2nd Phase",
    dna: {
      mo: "Window removal",
      target: "Residential",
      time: "Night (01:30-03:00)"
    },
    suspects: ["Unknown"],
    vehicles: ["White SUV (Partial Plate KA01)"]
  };

  return (
    <div className="h-full flex flex-col p-6 max-w-7xl mx-auto">
      <header className="mb-8">
        <h1 className="text-2xl font-semibold text-textPrimary tracking-tight">Case Comparison Analysis</h1>
        <p className="text-textSecondary font-mono text-sm mt-1">DRISHTI Engine suggests a 92% similarity between these cases.</p>
      </header>
      
      <div className="flex-1 grid grid-cols-2 gap-8 min-h-0">
        {/* Case A */}
        <div className="bg-surface border border-border rounded-lg flex flex-col overflow-hidden">
          <div className="p-4 border-b border-border bg-surfaceElevated flex items-center justify-between">
            <div>
              <div className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-1">Case A</div>
              <h2 className="text-lg font-medium text-textPrimary">{caseA.id}</h2>
            </div>
            <span className="px-2 py-1 bg-background border border-border rounded text-xs font-mono text-textSecondary">
              {caseA.title}
            </span>
          </div>
          <div className="p-6 overflow-y-auto space-y-6">
            <section>
              <h3 className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-3">Crime DNA</h3>
              <div className="space-y-3">
                <div className="flex items-start bg-verified/10 p-2 rounded border border-verified/20">
                  <Activity className="w-4 h-4 mr-3 text-verified mt-0.5" />
                  <div>
                    <div className="text-xs text-textSecondary font-mono">Modus Operandi</div>
                    <div className="text-sm text-textPrimary">{caseA.dna.mo}</div>
                  </div>
                </div>
                <div className="flex items-start bg-verified/10 p-2 rounded border border-verified/20">
                  <MapPin className="w-4 h-4 mr-3 text-verified mt-0.5" />
                  <div>
                    <div className="text-xs text-textSecondary font-mono">Target Type</div>
                    <div className="text-sm text-textPrimary">{caseA.dna.target}</div>
                  </div>
                </div>
              </div>
            </section>

            <section>
              <h3 className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-3">Entities</h3>
              <div className="space-y-2">
                <div className="text-sm text-textPrimary border border-border p-2 rounded bg-background flex items-center">
                  <User className="w-4 h-4 mr-2 text-textSecondary" /> {caseA.suspects[0]}
                </div>
                <div className="text-sm text-textPrimary border border-border p-2 rounded bg-background flex items-center bg-verified/10 border-verified/20">
                  <FileText className="w-4 h-4 mr-2 text-verified" /> {caseA.vehicles[0]}
                </div>
              </div>
            </section>
          </div>
        </div>

        {/* Case B */}
        <div className="bg-surface border border-border rounded-lg flex flex-col overflow-hidden">
          <div className="p-4 border-b border-border bg-surfaceElevated flex items-center justify-between">
            <div>
              <div className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-1">Case B</div>
              <h2 className="text-lg font-medium text-textPrimary">{caseB.id}</h2>
            </div>
            <span className="px-2 py-1 bg-background border border-border rounded text-xs font-mono text-textSecondary">
              {caseB.title}
            </span>
          </div>
          <div className="p-6 overflow-y-auto space-y-6">
            <section>
              <h3 className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-3">Crime DNA</h3>
              <div className="space-y-3">
                <div className="flex items-start bg-verified/10 p-2 rounded border border-verified/20 relative">
                  <Activity className="w-4 h-4 mr-3 text-verified mt-0.5" />
                  <div>
                    <div className="text-xs text-textSecondary font-mono">Modus Operandi</div>
                    <div className="text-sm text-textPrimary">{caseB.dna.mo}</div>
                  </div>
                  <div className="absolute right-2 top-2"><Check className="w-4 h-4 text-verified" /></div>
                </div>
                <div className="flex items-start bg-verified/10 p-2 rounded border border-verified/20 relative">
                  <MapPin className="w-4 h-4 mr-3 text-verified mt-0.5" />
                  <div>
                    <div className="text-xs text-textSecondary font-mono">Target Type</div>
                    <div className="text-sm text-textPrimary">{caseB.dna.target}</div>
                  </div>
                  <div className="absolute right-2 top-2"><Check className="w-4 h-4 text-verified" /></div>
                </div>
              </div>
            </section>

            <section>
              <h3 className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-3">Entities</h3>
              <div className="space-y-2">
                <div className="text-sm text-textPrimary border border-border p-2 rounded bg-background flex items-center">
                  <User className="w-4 h-4 mr-2 text-textSecondary" /> {caseB.suspects[0]}
                </div>
                <div className="text-sm text-textPrimary border border-border p-2 rounded bg-background flex items-center bg-verified/10 border-verified/20 relative">
                  <FileText className="w-4 h-4 mr-2 text-verified" /> {caseB.vehicles[0]}
                  <div className="absolute right-2 top-2"><Check className="w-4 h-4 text-verified" /></div>
                </div>
              </div>
            </section>
          </div>
        </div>
      </div>
      
      {/* Bottom Action Bar */}
      <div className="mt-8 pt-4 border-t border-border flex justify-between items-center">
         <div className="text-sm font-mono text-textSecondary flex items-center">
           <Activity className="w-4 h-4 mr-2 text-hypothesis" />
           Recommendation: Merge cases to track Serial Pattern.
         </div>
         <div className="flex space-x-3">
           <button className="px-4 py-2 bg-surfaceElevated border border-border text-textPrimary font-medium rounded hover:border-textSecondary transition-colors">
             Reject Link
           </button>
           <button className="px-4 py-2 bg-hypothesis text-white font-medium rounded hover:bg-hypothesis/90 transition-colors">
             Generate Hypothesis & Merge
           </button>
         </div>
      </div>
    </div>
  );
}
