"use client";

import { useState } from "react";
import { 
  Lightbulb, 
  CheckCircle2, 
  XCircle, 
  AlertTriangle, 
  FileText, 
  ShieldCheck, 
  ArrowRight,
  HelpCircle,
  Activity
} from "lucide-react";

export default function HypothesesPage() {
  const [selectedHypo, setSelectedHypo] = useState({
    id: "hypo-101",
    title: "Cross-District Identity Duplicate: Ramesh @ 'Blade' Kumar",
    description: "Probabilistic entity resolution discovered identical suspect matching FIR #102 (Bengaluru Urban) and FIR #88 (Mysuru). Shared phone number +91-9845012345, modus operandi, and vehicle KA-01-MJ-9921.",
    confidence: 0.88,
    status: "PENDING",
    priority: "HIGH",
    generated_by: "Identity Intelligence Engine",
    supporting_evidence: [
      {
        description: "Phone number +91-9845012345 extracted from both FIR statements",
        source: "FIR #102/2024 & FIR #88/2024",
        weight: 0.95,
      },
      {
        description: "Identical MO pattern: Commercial jewelry lock snapping between 02:00 and 04:00 AM",
        source: "Crime DNA Engine Vector Match",
        weight: 0.84,
      },
      {
        description: "Father's name exact match: Suresh Kumar",
        source: "Complainant Witness Statement",
        weight: 0.90,
      },
    ],
    contradictions: [
      {
        description: "Registered residence in Hassan district (180 km from Mysuru crime scene)",
        source: "Aadhaar Local Address Record",
        weight: 0.32,
      },
    ],
    reasoning_chain: [
      "Step 1: Fellegi-Sunter phonetic blocking matched 'Blade' alias with Ramesh Kumar",
      "Step 2: Co-occurrence of phone number +91-9845012345 surfaced across 2 district FIRs",
      "Step 3: Graph traversal established shared vehicle ownership (KA-01-MJ-9921)",
      "Step 4: Composite evidence score calculated: 0.88 (High Confidence)",
    ],
    unknowns: [
      "Aadhaar biometric validation pending lab clearance",
      "CCTV footage from Mysuru toll plaza unparsed",
    ],
    recommended_actions: [
      {
        action: "VERIFY_IDENTITY",
        description: "Issue cross-district alert to Mysuru Crime Branch IO for biometric verification",
        priority: "HIGH",
      },
      {
        action: "CROSS_CHECK_RECORDS",
        description: "Run call data record (CDR) overlap analysis for +91-9845012345",
        priority: "MEDIUM",
      },
    ],
  });

  return (
    <div className="space-y-6">
      {/* Title */}
      <div className="flex items-center justify-between border-b border-border pb-4">
        <div>
          <h1 className="text-xl font-bold text-textPrimary flex items-center gap-2">
            <Lightbulb className="w-5 h-5 text-hypothesis" />
            Hypothesis Discovery Workspace
          </h1>
          <p className="text-xs text-textSecondary mt-1">
            Explainable, evidence-backed investigative hypotheses surfaced automatically by DRISHTI engines.
          </p>
        </div>
        <div className="flex items-center gap-2">
          <span className="px-3 py-1 bg-surfaceElevated border border-border text-xs font-mono text-textSecondary rounded">
            FILTER: PENDING REVIEW
          </span>
        </div>
      </div>

      {/* Main Grid: Card detail + Review panel */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Left Column: Evidence Card */}
        <div className="lg:col-span-2 space-y-6">
          <div className="bg-surface border border-border rounded-xl p-6 space-y-6 shadow-lg">
            {/* Header info */}
            <div className="space-y-2">
              <div className="flex items-center justify-between">
                <span className="px-3 py-1 bg-hypothesis/20 text-hypothesis border border-hypothesis/40 text-xs font-mono font-bold rounded">
                  {selectedHypo.generated_by}
                </span>
                <div className="flex items-center gap-2 font-mono text-xs">
                  <span className="text-textSecondary">Confidence Score:</span>
                  <span className="px-2.5 py-0.5 bg-emerald-500/20 text-emerald-400 font-bold rounded border border-emerald-500/30">
                    {(selectedHypo.confidence * 100).toFixed(0)}%
                  </span>
                </div>
              </div>

              <h2 className="text-lg font-bold text-textPrimary">{selectedHypo.title}</h2>
              <p className="text-xs text-textSecondary leading-relaxed">{selectedHypo.description}</p>
            </div>

            {/* Supporting Evidence */}
            <div className="space-y-3">
              <h3 className="text-xs font-bold text-emerald-400 uppercase tracking-wider flex items-center gap-2">
                <CheckCircle2 className="w-4 h-4" /> Supporting Evidence ({selectedHypo.supporting_evidence.length})
              </h3>
              <div className="space-y-2">
                {selectedHypo.supporting_evidence.map((ev, idx) => (
                  <div key={idx} className="bg-surfaceElevated/60 border border-emerald-500/20 p-3 rounded-lg flex items-start justify-between">
                    <div className="space-y-1">
                      <p className="text-xs text-textPrimary">{ev.description}</p>
                      <p className="text-[10px] font-mono text-textSecondary">SOURCE: {ev.source}</p>
                    </div>
                    <span className="text-[10px] font-mono text-emerald-400 bg-emerald-500/10 px-2 py-0.5 rounded">
                      Weight: {ev.weight}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            {/* Contradictions */}
            <div className="space-y-3">
              <h3 className="text-xs font-bold text-rose-400 uppercase tracking-wider flex items-center gap-2">
                <XCircle className="w-4 h-4" /> Contradicting Factors ({selectedHypo.contradictions.length})
              </h3>
              <div className="space-y-2">
                {selectedHypo.contradictions.map((cd, idx) => (
                  <div key={idx} className="bg-surfaceElevated/60 border border-rose-500/20 p-3 rounded-lg flex items-start justify-between">
                    <div className="space-y-1">
                      <p className="text-xs text-textPrimary">{cd.description}</p>
                      <p className="text-[10px] font-mono text-textSecondary">SOURCE: {cd.source}</p>
                    </div>
                    <span className="text-[10px] font-mono text-rose-400 bg-rose-500/10 px-2 py-0.5 rounded">
                      Weight: {cd.weight}
                    </span>
                  </div>
                ))}
              </div>
            </div>

            {/* Reasoning Chain */}
            <div className="space-y-3">
              <h3 className="text-xs font-bold text-textPrimary uppercase tracking-wider flex items-center gap-2 font-mono">
                <Activity className="w-4 h-4 text-accent" /> Deterministic Reasoning Chain
              </h3>
              <div className="bg-surfaceElevated/80 border border-border p-3.5 rounded-lg space-y-2 font-mono text-xs text-textSecondary">
                {selectedHypo.reasoning_chain.map((step, idx) => (
                  <div key={idx} className="flex items-baseline gap-2">
                    <span className="text-accent font-bold">›</span>
                    <span>{step}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Unknowns & Missing Data */}
            <div className="space-y-3">
              <h3 className="text-xs font-bold text-amber-400 uppercase tracking-wider flex items-center gap-2">
                <HelpCircle className="w-4 h-4" /> Flagged Unknowns & Missing Data
              </h3>
              <ul className="list-disc list-inside space-y-1 text-xs text-textSecondary font-mono">
                {selectedHypo.unknowns.map((uk, idx) => (
                  <li key={idx}>{uk}</li>
                ))}
              </ul>
            </div>
          </div>
        </div>

        {/* Right Column: Recommended Verification Actions & Officer Review */}
        <div className="space-y-6">
          {/* Recommended Verification */}
          <div className="bg-surface border border-border rounded-xl p-5 space-y-4 shadow-md">
            <h3 className="text-xs font-bold text-textPrimary uppercase tracking-wider flex items-center gap-2">
              <ShieldCheck className="w-4 h-4 text-accent" /> Recommended Verification Steps
            </h3>
            <div className="space-y-3">
              {selectedHypo.recommended_actions.map((act, idx) => (
                <div key={idx} className="bg-surfaceElevated border border-accent/30 p-3.5 rounded-lg space-y-2">
                  <div className="flex items-center justify-between">
                    <span className="px-2 py-0.5 bg-accent/20 text-accent text-[10px] font-mono font-bold rounded">
                      {act.action}
                    </span>
                    <span className="text-[10px] font-mono text-rose-400">PRIORITY: {act.priority}</span>
                  </div>
                  <p className="text-xs text-textPrimary leading-relaxed">{act.description}</p>
                </div>
              ))}
            </div>
          </div>

          {/* Human-in-the-loop Officer Actions */}
          <div className="bg-surface border border-border rounded-xl p-5 space-y-4 shadow-md">
            <h3 className="text-xs font-bold text-textPrimary uppercase tracking-wider">
              Officer Determination
            </h3>
            <p className="text-xs text-textSecondary">
              Review evidence above. Your determination directly tunes future hypothesis engines.
            </p>

            <div className="space-y-2 pt-2">
              <button className="w-full py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white font-semibold text-xs rounded-lg transition-all flex items-center justify-center gap-2 shadow">
                <CheckCircle2 className="w-4 h-4" /> Approve Hypothesis & Issue Alert
              </button>
              <button className="w-full py-2.5 bg-surfaceElevated hover:bg-border text-textPrimary font-semibold text-xs rounded-lg border border-border transition-all flex items-center justify-center gap-2">
                Mark for Investigation
              </button>
              <button className="w-full py-2.5 bg-rose-950/40 hover:bg-rose-900/40 text-rose-400 font-semibold text-xs rounded-lg border border-rose-800/40 transition-all flex items-center justify-center gap-2">
                <XCircle className="w-4 h-4" /> Reject Hypothesis
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
