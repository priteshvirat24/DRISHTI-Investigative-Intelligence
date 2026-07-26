"use client";

import { Clock, ShieldAlert, FileText, User } from "lucide-react";

export default function InvestigationTimeline() {
  const events = [
    { id: 1, type: 'CRIME', title: 'Burglary Reported', time: '2026-07-24 02:30', desc: 'Entry via removed window. Gold missing.', icon: <ShieldAlert className="w-4 h-4 text-warning" /> },
    { id: 2, type: 'EVIDENCE', title: 'CCTV Footage Analyzed', time: '2026-07-24 14:15', desc: 'White SUV identified in vicinity (KA01-XYZ-1234).', icon: <FileText className="w-4 h-4 text-accent" /> },
    { id: 3, type: 'CRIME', title: 'Second Burglary Reported', time: '2026-07-25 03:10', desc: 'Identical MO detected.', icon: <ShieldAlert className="w-4 h-4 text-warning" /> },
    { id: 4, type: 'HYPOTHESIS', title: 'Serial Pattern Detected', time: '2026-07-25 08:00', desc: 'DRISHTI generated serial pattern hypothesis with 89% confidence.', icon: <Activity className="w-4 h-4 text-hypothesis" /> },
    { id: 5, type: 'ARREST', title: 'Suspect Apprehended', time: '2026-07-26 10:45', desc: 'Ramesh Kumar arrested near toll gate in White SUV.', icon: <User className="w-4 h-4 text-verified" /> },
  ];

  return (
    <div className="bg-surface border border-border rounded-lg p-6 w-full max-w-3xl mx-auto h-full overflow-y-auto">
      <h3 className="text-sm font-mono text-textSecondary uppercase tracking-wider mb-8 flex items-center">
        <Clock className="w-4 h-4 mr-2" />
        Temporal Reconstruction
      </h3>
      
      <div className="relative border-l border-border ml-3 space-y-8">
        {events.map((ev, index) => (
          <div key={ev.id} className="relative pl-8">
            <div className="absolute -left-3.5 top-1 bg-surface border border-border rounded-full p-1.5 shadow-sm">
              {ev.icon}
            </div>
            <div>
              <div className="flex items-baseline space-x-3 mb-1">
                <h4 className="text-base font-medium text-textPrimary tracking-tight">{ev.title}</h4>
                <span className="text-xs font-mono text-textSecondary">{ev.time}</span>
              </div>
              <p className="text-sm text-textSecondary leading-relaxed">{ev.desc}</p>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

function Activity(props: any) {
  return (
    <svg {...props} xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
      <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline>
    </svg>
  );
}
