"use client";

import { useState } from "react";
import { Send, Terminal, Link2, ShieldAlert } from "lucide-react";

export default function CopilotPage() {
  const [messages, setMessages] = useState([
    {
      role: "system",
      content: "DRISHTI Investigative Copilot Online. All responses are strictly grounded in verified database evidence."
    },
    {
      role: "user",
      content: "Why did the confidence for the 'South Bengaluru Burglary Series' hypothesis increase today?"
    },
    {
      role: "assistant",
      content: "Confidence increased from 71% to 89% because a new piece of evidence was linked to the hypothesis today.",
      citations: [
        { id: "EV-992", text: "CCTV/Traffic API confirmed a White SUV (Partial KA01) near FIR/2026/103 at 01:45 AM." },
        { id: "RULE-2A", text: "Evidence Scoring Engine: +18% for Spatial-Temporal match with Crime DNA." }
      ]
    }
  ]);
  const [input, setInput] = useState("");

  const handleSend = (e: React.FormEvent) => {
    e.preventDefault();
    if (!input.trim()) return;
    setMessages([...messages, { role: "user", content: input }]);
    setInput("");
    // Mock response
    setTimeout(() => {
      setMessages(prev => [...prev, {
        role: "assistant",
        content: "I cannot answer this question without generating unverified assumptions. Please specify a suspect, case, or vehicle to query the evidence graph.",
        citations: []
      }]);
    }, 1000);
  };

  return (
    <div className="h-full flex flex-col max-w-4xl mx-auto py-6">
      <header className="mb-6 border-b border-border pb-4 flex items-center">
        <Terminal className="w-6 h-6 text-textSecondary mr-3" />
        <div>
          <h1 className="text-xl font-semibold text-textPrimary tracking-tight">Investigative Copilot</h1>
          <p className="text-sm font-mono text-textSecondary mt-1 flex items-center">
             <ShieldAlert className="w-3 h-3 text-verified mr-1" />
             Strict Evidence-Grounding Active
          </p>
        </div>
      </header>

      <div className="flex-1 min-h-0 overflow-y-auto space-y-6 pb-6">
        {messages.map((msg, i) => (
          <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
            <div className={`max-w-[80%] rounded-lg p-4 ${
              msg.role === 'user' ? 'bg-surfaceElevated border border-border' : 
              msg.role === 'system' ? 'bg-background border border-border font-mono text-xs text-textSecondary uppercase tracking-wider' :
              'bg-surface border border-border'
            }`}>
              <p className="text-sm text-textPrimary leading-relaxed whitespace-pre-wrap">{msg.content}</p>
              
              {/* Citations block for assistant */}
              {msg.role === 'assistant' && msg.citations && msg.citations.length > 0 && (
                <div className="mt-4 pt-3 border-t border-border">
                  <h4 className="text-xs font-mono text-textSecondary uppercase tracking-wider mb-2 flex items-center">
                    <Link2 className="w-3 h-3 mr-1" /> Evidence Citations
                  </h4>
                  <ul className="space-y-2">
                    {msg.citations.map((cit: any, j: number) => (
                      <li key={j} className="text-xs text-textSecondary bg-background p-2 rounded border border-border flex items-start">
                        <span className="font-mono text-accent mr-2">{cit.id}</span>
                        {cit.text}
                      </li>
                    ))}
                  </ul>
                </div>
              )}
            </div>
          </div>
        ))}
      </div>

      <form onSubmit={handleSend} className="shrink-0 relative">
        <div className="absolute inset-x-0 -top-8 h-8 bg-gradient-to-t from-background to-transparent pointer-events-none" />
        <div className="flex items-center bg-surface border border-border rounded-lg overflow-hidden focus-within:border-textSecondary transition-colors">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder="Ask a question about an investigation..."
            className="flex-1 bg-transparent border-none outline-none text-sm text-textPrimary px-4 py-4"
          />
          <button 
            type="submit"
            className="p-4 text-textSecondary hover:text-accent transition-colors disabled:opacity-50"
            disabled={!input.trim()}
          >
            <Send className="w-5 h-5" />
          </button>
        </div>
        <div className="text-center mt-2">
          <span className="text-xs font-mono text-textSecondary">
             AI can make mistakes. Always verify citations against original reports.
          </span>
        </div>
      </form>
    </div>
  );
}
