import CrimeMap from "@/components/map/CrimeMap";
import { MapPin } from "lucide-react";

export default function MapPage() {
  return (
    <div className="h-full flex flex-col p-4">
      <header className="mb-4 flex items-center justify-between shrink-0">
        <div className="flex items-center space-x-3">
          <MapPin className="w-6 h-6 text-textSecondary" />
          <h1 className="text-xl font-semibold text-textPrimary tracking-tight">Geospatial Intelligence Map</h1>
        </div>
        <div className="flex space-x-2">
          <button className="px-3 py-1.5 bg-surfaceElevated hover:bg-border border border-border rounded text-sm text-textPrimary transition-colors font-mono">
            Time: Last 48h
          </button>
          <button className="px-3 py-1.5 bg-surfaceElevated hover:bg-border border border-border rounded text-sm text-textPrimary transition-colors font-mono">
            View: Heatmap
          </button>
        </div>
      </header>
      <div className="flex-1 min-h-0 relative">
        <CrimeMap />
      </div>
    </div>
  );
}
