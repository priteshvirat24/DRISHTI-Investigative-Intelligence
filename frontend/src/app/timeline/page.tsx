import InvestigationTimeline from "@/components/timeline/InvestigationTimeline";
import { Clock } from "lucide-react";

export default function TimelinePage() {
  return (
    <div className="h-full flex flex-col p-4">
      <header className="mb-8 flex items-center justify-between shrink-0 max-w-3xl mx-auto w-full">
        <div className="flex items-center space-x-3">
          <Clock className="w-6 h-6 text-textSecondary" />
          <h1 className="text-xl font-semibold text-textPrimary tracking-tight">Temporal Investigation</h1>
        </div>
        <div className="flex space-x-2">
          <button className="px-3 py-1.5 bg-surfaceElevated hover:bg-border border border-border rounded text-sm text-textPrimary transition-colors font-mono">
            Filter: All Events
          </button>
        </div>
      </header>
      <div className="flex-1 min-h-0 relative">
        <InvestigationTimeline />
      </div>
    </div>
  );
}
