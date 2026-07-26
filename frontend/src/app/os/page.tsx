"use client";

import { useQuery } from "@tanstack/react-query";
import IntelligenceCard from "@/components/IntelligenceCard";
import { AlertCircle } from "lucide-react";

const fetchHypotheses = async () => {
  try {
    const res = await fetch("http://localhost:8000/api/v1/hypotheses");
    if (!res.ok) throw new Error("Network error");
    return res.json();
  } catch (e) {
    // Fallback to demo data if backend is not running yet during setup
    return [
      {
        id: "HYP-892",
        type: "SERIAL_PATTERN",
        title: "Emerging Burglary Pattern in South Bengaluru",
        confidence: 89,
        timestamp: "10 mins ago",
        reasoning: "The Crime DNA engine identified 3 highly similar cases across Jayanagar and JP Nagar within 48 hours. All share the identical MO (Window removal) and similar stolen items.",
        evidence: [
          { description: "Identical MO (Crime DNA Similarity 92%)" },
          { description: "White SUV seen near 2 of 3 crime scenes" },
          { description: "Geographic proximity (all within 5km radius)" }
        ],
        contradictions: []
      },
      {
        id: "HYP-893",
        type: "DUPLICATE_IDENTITY",
        title: "Suspect 'Ramesh Kumar' may be alias for 'Suresh H'",
        confidence: 81,
        timestamp: "1 hr ago",
        reasoning: "Identity Resolution engine detected identical Aadhaar numbers and high phonetic similarity between first names in distinct FIRs.",
        evidence: [
          { description: "Exact match on Aadhaar last 4 digits (8912)" },
          { description: "Phonetic Similarity (Soundex R520/S620 overlap)" }
        ],
        contradictions: [
          { description: "Different stated age (32 vs 45)" }
        ]
      }
    ];
  }
};

export default function Home() {
  const { data: hypotheses = [], isLoading } = useQuery({
    queryKey: ["hypotheses"],
    queryFn: fetchHypotheses
  });

  return (
    <div className="max-w-5xl mx-auto py-8">
      <header className="mb-10">
        <h1 className="text-3xl font-semibold text-textPrimary tracking-tight mb-2">Good Morning, Officer.</h1>
        <p className="text-textSecondary font-mono text-sm">
          Since your last login, DRISHTI has processed 42 new FIRs and generated <span className="text-hypothesis font-bold">3 new hypotheses</span>.
        </p>
      </header>

      {/* Priority Alert Box */}
      <div className="mb-10 border border-warning/30 bg-warning/5 rounded-lg p-5 flex items-start">
        <AlertCircle className="w-5 h-5 text-warning mt-0.5 mr-4 shrink-0" />
        <div>
          <h4 className="text-sm font-mono text-warning uppercase tracking-wider mb-1">Priority Investigation Update</h4>
          <p className="text-textPrimary leading-relaxed">
            Confidence in <span className="font-semibold text-white cursor-pointer hover:underline">Burglary Series — South Bengaluru</span> increased from 71% &rarr; 89%. 
            New vehicle evidence connected from CCTV feed integration.
          </p>
        </div>
      </div>

      <section>
        <h2 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-4 border-b border-border pb-2">
          Discovery Feed
        </h2>
        
          {isLoading ? (
            <div className="text-textSecondary text-sm font-mono animate-pulse p-4 border border-border bg-surface">Fetching intelligence insights...</div>
          ) : (
            hypotheses.map((hyp: any) => (
              <IntelligenceCard key={hyp.id} hypothesis={hyp} />
            ))
          )}
      </section>
    </div>
  );
}
