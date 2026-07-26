export default function RightPanel() {
  return (
    <aside className="w-80 bg-surfaceElevated border-l border-border hidden xl:flex flex-col h-full shrink-0">
      <div className="p-4 border-b border-border font-mono text-xs uppercase tracking-wider text-textSecondary">
        Context Panel
      </div>
      <div className="flex-1 overflow-y-auto p-4">
        <p className="text-sm text-textSecondary">Select an entity in the workspace to view details here.</p>
      </div>
    </aside>
  );
}
