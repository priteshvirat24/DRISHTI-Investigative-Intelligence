"use client";

import { useState } from "react";
import { ChevronDown, ChevronRight, Activity, MapPin, Network, Clock, ShieldAlert, CheckCircle2 } from "lucide-react";

export default function IntelligenceCard({ hypothesis }: { hypothesis: any }) {
  const [expanded, setExpanded] = useState(false);
  
  return (
    <div className="bg-surface border border-border rounded-lg overflow-hidden hover:border-border/80 transition-colors mb-4">
      {/* Header */}
      <div 
        className="p-4 flex items-start cursor-pointer hover:bg-surfaceElevated transition-colors"
        onClick={() => setExpanded(!expanded)}
      >
        <div className="flex-1">
          <div className="flex items-center space-x-2 mb-1">
            <span className="text-xs font-mono font-medium text-hypothesis uppercase tracking-wider">
              {hypothesis.type || "HYPOTHESIS"}
            </span>
            <span className="text-xs text-textSecondary">&bull;</span>
            <span className="text-xs text-textSecondary font-mono">{hypothesis.timestamp || "Just now"}</span>
          </div>
          <h3 className="text-lg font-medium text-textPrimary leading-tight">
            {hypothesis.title}
          </h3>
        </div>
        
        <div className="flex flex-col items-end ml-4">
          <div className="text-2xl font-mono text-white mb-1">
            {hypothesis.confidence}%
          </div>
          <div className="text-xs font-mono text-verified flex items-center">
            <Activity className="w-3 h-3 mr-1" />
            +18% 
          </div>
        </div>
      </div>
      
      {/* Expanded Content */}
      {expanded && (
        <div className="border-t border-border p-4 bg-surface/50">
          <div className="mb-6">
            <h4 className="text-xs font-mono uppercase text-textSecondary mb-2 tracking-wider">Reasoning Chain</h4>
            <p className="text-sm text-textPrimary leading-relaxed">{hypothesis.reasoning}</p>
          </div>
          
          <div className="grid grid-cols-2 gap-6">
            <div>
              <h4 className="text-xs font-mono uppercase text-textSecondary mb-3 tracking-wider flex items-center">
                <CheckCircle2 className="w-4 h-4 mr-2 text-verified" />
                Supporting Evidence
              </h4>
              <ul className="space-y-3">
                {hypothesis.evidence?.map((item: any, i: number) => (
                  <li key={i} className="text-sm flex items-start">
                    <span className="text-verified mr-2 mt-0.5">•</span>
                    <span className="text-textPrimary">{item.description}</span>
                  </li>
                ))}
              </ul>
            </div>
            
            <div>
              <h4 className="text-xs font-mono uppercase text-textSecondary mb-3 tracking-wider flex items-center">
                <ShieldAlert className="w-4 h-4 mr-2 text-contradiction" />
                Contradictions
              </h4>
              <ul className="space-y-3">
                {hypothesis.contradictions?.length ? (
                  hypothesis.contradictions.map((item: any, i: number) => (
                    <li key={i} className="text-sm flex items-start">
                      <span className="text-contradiction mr-2 mt-0.5">•</span>
                      <span className="text-textPrimary">{item.description}</span>
                    </li>
                  ))
                ) : (
                  <li className="text-sm text-textSecondary italic">None detected.</li>
                )}
              </ul>
            </div>
          </div>
          
          <div className="mt-6 pt-4 border-t border-border flex space-x-4">
             <button className="flex items-center px-3 py-1.5 bg-surfaceElevated hover:bg-border rounded text-xs font-mono text-textPrimary transition-colors">
               <Network className="w-3.5 h-3.5 mr-2" />
               View Graph
             </button>
             <button className="flex items-center px-3 py-1.5 bg-surfaceElevated hover:bg-border rounded text-xs font-mono text-textPrimary transition-colors">
               <MapPin className="w-3.5 h-3.5 mr-2" />
               View Map
             </button>
             <button className="flex items-center px-3 py-1.5 bg-surfaceElevated hover:bg-border rounded text-xs font-mono text-textPrimary transition-colors">
               <Clock className="w-3.5 h-3.5 mr-2" />
               View Timeline
             </button>
          </div>
        </div>
      )}
    </div>
  );
}
