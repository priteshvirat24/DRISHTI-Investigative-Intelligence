"use client";

import { useEffect, useState } from "react";
import { Command } from "cmdk";
import { Search, Map, Activity, FileText, User, GitCommit } from "lucide-react";
import { useRouter } from "next/navigation";

export default function CommandPalette() {
  const [open, setOpen] = useState(false);
  const router = useRouter();

  // Toggle the menu when ⌘K is pressed
  useEffect(() => {
    const down = (e: KeyboardEvent) => {
      if (e.key === "k" && (e.metaKey || e.ctrlKey)) {
        e.preventDefault();
        setOpen((open) => !open);
      }
    };

    document.addEventListener("keydown", down);
    return () => document.removeEventListener("keydown", down);
  }, []);

  if (!open) return null;

  return (
    <div className="fixed inset-0 bg-background/80 backdrop-blur-sm z-50 flex items-start justify-center pt-32">
      <div className="w-[600px] bg-surfaceElevated border border-border rounded-lg shadow-2xl overflow-hidden flex flex-col">
        <Command
          onKeyDown={(e) => {
            if (e.key === "Escape") setOpen(false);
          }}
          className="w-full flex flex-col"
        >
          <div className="flex items-center border-b border-border px-3">
            <Search className="w-5 h-5 text-textSecondary mr-2" />
            <Command.Input 
              autoFocus
              placeholder="Type a command or search..." 
              className="flex-1 h-14 bg-transparent outline-none text-textPrimary placeholder:text-textSecondary font-sans"
            />
          </div>

          <Command.List className="max-h-[400px] overflow-y-auto p-2">
            <Command.Empty className="py-6 text-center text-sm text-textSecondary">
              No results found.
            </Command.Empty>

            <Command.Group heading="Navigation" className="px-2 py-2 text-xs font-mono text-textSecondary uppercase tracking-wider">
              <Command.Item 
                onSelect={() => { router.push('/'); setOpen(false); }}
                className="flex items-center px-2 py-3 mt-1 text-sm text-textPrimary rounded cursor-pointer aria-selected:bg-accent aria-selected:text-white"
              >
                <Activity className="w-4 h-4 mr-3" />
                Morning Briefing
              </Command.Item>
              <Command.Item 
                onSelect={() => { router.push('/graph'); setOpen(false); }}
                className="flex items-center px-2 py-3 mt-1 text-sm text-textPrimary rounded cursor-pointer aria-selected:bg-accent aria-selected:text-white"
              >
                <GitCommit className="w-4 h-4 mr-3" />
                Knowledge Graph
              </Command.Item>
              <Command.Item 
                onSelect={() => { router.push('/map'); setOpen(false); }}
                className="flex items-center px-2 py-3 mt-1 text-sm text-textPrimary rounded cursor-pointer aria-selected:bg-accent aria-selected:text-white"
              >
                <Map className="w-4 h-4 mr-3" />
                Crime Map
              </Command.Item>
            </Command.Group>

            <Command.Group heading="Actions" className="px-2 py-2 text-xs font-mono text-textSecondary uppercase tracking-wider mt-2">
              <Command.Item 
                onSelect={() => { console.log('Generate report'); setOpen(false); }}
                className="flex items-center px-2 py-3 mt-1 text-sm text-textPrimary rounded cursor-pointer aria-selected:bg-accent aria-selected:text-white"
              >
                <FileText className="w-4 h-4 mr-3" />
                Generate Investigation Brief
              </Command.Item>
              <Command.Item 
                onSelect={() => { router.push('/compare'); setOpen(false); }}
                className="flex items-center px-2 py-3 mt-1 text-sm text-textPrimary rounded cursor-pointer aria-selected:bg-accent aria-selected:text-white"
              >
                <User className="w-4 h-4 mr-3" />
                Compare Cases
              </Command.Item>
            </Command.Group>
          </Command.List>
        </Command>
      </div>
    </div>
  );
}
