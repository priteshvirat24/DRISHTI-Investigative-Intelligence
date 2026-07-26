"use client";

import { Activity, CheckCircle2, ShieldAlert, FileText, ArrowLeft, MoreHorizontal, User, MapPin } from "lucide-react";
import Link from "next/link";

export default function HypothesisWorkspace({ params }: { params: { id: string } }) {
  // Mock data for the workspace
  const hyp = {
    id: params.id,
    type: "SERIAL_PATTERN",
    title: "Emerging Burglary Pattern in South Bengaluru",
    confidence: 89,
    status: "OPEN",
    reasoning: "The Crime DNA engine identified 3 highly similar cases across Jayanagar and JP Nagar within 48 hours. All share the identical MO (Window removal) and similar stolen items.",
    evidence: [
      { id: "EV-1", desc: "Identical MO (Crime DNA Similarity 92%)", source: "FIR/2026/102" },
      { id: "EV-2", desc: "White SUV seen near 2 of 3 crime scenes", source: "CCTV/Traffic" }
    ],
    contradictions: [],
    recommended_actions: [
      "Compare latent fingerprints from FIR/102 and FIR/103",
      "Request toll-gate records for White SUVs in JP Nagar"
    ]
  };

  return (
    <div className="h-full flex flex-col max-w-7xl mx-auto py-6">
      {/* Top Bar / Breadcrumb */}
      <div className="mb-6 flex items-center justify-between">
        <div className="flex items-center space-x-4">
          <Link href="/" className="text-textSecondary hover:text-textPrimary transition-colors">
            <ArrowLeft className="w-5 h-5" />
          </Link>
          <div className="flex items-center space-x-2">
            <span className="text-xs font-mono font-medium text-hypothesis uppercase tracking-wider bg-hypothesis/10 px-2 py-1 rounded">
              {hyp.type}
            </span>
            <span className="text-textSecondary text-sm font-mono">{hyp.id}</span>
          </div>
        </div>
        <div className="flex items-center space-x-3">
           <button className="px-4 py-2 bg-verified text-black text-sm font-medium rounded hover:bg-verified/90 transition-colors">
             Accept & Merge
           </button>
           <button className="px-4 py-2 bg-surfaceElevated text-textPrimary text-sm font-medium rounded border border-border hover:border-textSecondary transition-colors">
             Reject
           </button>
           <button className="p-2 text-textSecondary hover:text-textPrimary rounded hover:bg-surfaceElevated transition-colors">
             <MoreHorizontal className="w-5 h-5" />
           </button>
        </div>
      </div>

      <div className="mb-8">
        <h1 className="text-3xl font-semibold text-textPrimary tracking-tight mb-3">
          {hyp.title}
        </h1>
        <div className="flex items-center space-x-6 text-sm text-textSecondary font-mono">
           <span className="flex items-center"><Activity className="w-4 h-4 mr-2" /> Confidence: {hyp.confidence}%</span>
           <span className="flex items-center"><FileText className="w-4 h-4 mr-2" /> 3 Linked Cases</span>
           <span className="flex items-center"><User className="w-4 h-4 mr-2" /> 0 Known Suspects</span>
        </div>
      </div>

      <div className="flex-1 grid grid-cols-12 gap-8 min-h-0">
        {/* Left Column: Reasoning & Actions */}
        <div className="col-span-8 flex flex-col space-y-6 overflow-y-auto pr-4">
          <section className="bg-surface border border-border p-6 rounded-lg">
            <h2 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-4 border-b border-border pb-2">
              Reasoning Chain
            </h2>
            <p className="text-textPrimary leading-relaxed">
              {hyp.reasoning}
            </p>
          </section>

          <section className="bg-surface border border-border p-6 rounded-lg flex-1">
            <h2 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-4 border-b border-border pb-2 flex items-center">
              <CheckCircle2 className="w-4 h-4 mr-2 text-verified" />
              Evidence Checklist
            </h2>
            <div className="space-y-4">
              {hyp.evidence.map(ev => (
                <div key={ev.id} className="flex items-start bg-surfaceElevated p-3 rounded border border-border/50">
                   <div className="mt-0.5 mr-3">
                     <input type="checkbox" className="w-4 h-4 rounded border-textSecondary bg-background text-accent focus:ring-accent" />
                   </div>
                   <div>
                     <p className="text-sm text-textPrimary">{ev.desc}</p>
                     <p className="text-xs text-textSecondary font-mono mt-1">Source: {ev.source}</p>
                   </div>
                </div>
              ))}
            </div>
          </section>
        </div>

        {/* Right Column: Context & Next Steps */}
        <div className="col-span-4 flex flex-col space-y-6 overflow-y-auto">
          <section className="bg-surface border border-border p-6 rounded-lg">
             <h2 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-4 border-b border-border pb-2">
              Recommended Actions
             </h2>
             <ul className="space-y-3">
               {hyp.recommended_actions.map((act, i) => (
                 <li key={i} className="text-sm text-textPrimary flex items-start">
                   <span className="text-accent mr-2 mt-0.5">&rarr;</span>
                   {act}
                 </li>
               ))}
             </ul>
          </section>

          <section className="bg-surface border border-border p-6 rounded-lg border-l-2 border-l-warning">
             <h2 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-4 border-b border-border pb-2 flex items-center">
              <ShieldAlert className="w-4 h-4 mr-2 text-warning" />
              Contradictions
             </h2>
             {hyp.contradictions.length === 0 ? (
               <p className="text-sm text-textSecondary italic">No logical contradictions detected.</p>
             ) : (
               <ul className="space-y-3">
                 {/* render contradictions */}
               </ul>
             )}
          </section>
        </div>
      </div>
    </div>
  );
}
