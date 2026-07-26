export default function BottomFeed() {
  return (
    <div className="h-8 bg-background border-t border-border flex items-center px-4 text-xs font-mono text-textSecondary shrink-0 overflow-hidden">
      <div className="flex space-x-6 animate-pulse">
        <span>[SYSTEM] DRISHTI Engine Online.</span>
        <span className="text-warning">[ALERT] Anomaly detected in FIR/2026/9123 timeline.</span>
        <span className="text-verified">[SYNC] Graph updated with 12 new nodes.</span>
      </div>
    </div>
  );
}
