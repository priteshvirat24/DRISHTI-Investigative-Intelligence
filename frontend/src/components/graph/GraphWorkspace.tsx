"use client";

import { useCallback, useState } from 'react';
import ReactFlow, { 
  Controls, 
  Background, 
  useNodesState, 
  useEdgesState,
  MarkerType,
  BackgroundVariant
} from 'reactflow';
import 'reactflow/dist/style.css';

const initialNodes = [
  { id: '1', position: { x: 250, y: 5 }, data: { label: 'FIR/2026/102' }, type: 'input', style: { background: '#1A1D24', color: '#E2E8F0', border: '1px solid #3B82F6', borderRadius: '4px' } },
  { id: '2', position: { x: 100, y: 100 }, data: { label: 'Suspect: Ramesh Kumar' }, style: { background: '#1A1D24', color: '#E2E8F0', border: '1px solid #2A2E39', borderRadius: '24px' } },
  { id: '3', position: { x: 400, y: 100 }, data: { label: 'Vehicle: KA01-XYZ-1234' }, style: { background: '#1A1D24', color: '#E2E8F0', border: '1px solid #2A2E39' } },
  { id: '4', position: { x: 250, y: 200 }, data: { label: 'Location: Jayanagar' }, style: { background: '#1A1D24', color: '#E2E8F0', border: '1px solid #2A2E39' } },
  { id: '5', position: { x: 100, y: 200 }, data: { label: 'Alias: Suresh H' }, style: { background: '#1A1D24', color: '#E2E8F0', border: '1px solid #EF4444', borderRadius: '24px' } },
];

const initialEdges = [
  { id: 'e1-2', source: '1', target: '2', label: 'HAS_SUSPECT', animated: true, style: { stroke: '#94A3B8' } },
  { id: 'e1-3', source: '1', target: '3', label: 'INVOLVES_VEHICLE', style: { stroke: '#94A3B8' } },
  { id: 'e1-4', source: '1', target: '4', label: 'OCCURRED_AT', style: { stroke: '#94A3B8' } },
  { id: 'e2-5', source: '2', target: '5', label: 'SIMILAR_TO (89%)', animated: true, style: { stroke: '#F59E0B' }, markerEnd: { type: MarkerType.ArrowClosed, color: '#F59E0B' } },
];

export default function GraphWorkspace() {
  const [nodes, setNodes, onNodesChange] = useNodesState(initialNodes);
  const [edges, setEdges, onEdgesChange] = useEdgesState(initialEdges);

  // Fetch real graph data on mount
  useState(() => {
    fetch("http://localhost:8000/api/v1/graph")
      .then(res => {
        if (!res.ok) throw new Error("Network fallback");
        return res.json();
      })
      .then(data => {
        // Enforce 500 node cap for performance stability
        if (data.nodes && data.nodes.length > 0) {
          const cappedNodes = data.nodes.slice(0, 500);
          setNodes(cappedNodes);
          setEdges(data.edges || []);
        }
      })
      .catch(() => {
        // Silent fallback for demo if API isn't populated
      });
  });

  return (
    <div className="w-full h-full border border-border rounded-lg overflow-hidden bg-background">
      <ReactFlow
        nodes={nodes}
        edges={edges}
        onNodesChange={onNodesChange}
        onEdgesChange={onEdgesChange}
        fitView
        className="bg-background"
      >
        <Background variant={BackgroundVariant.Dots} gap={12} size={1} color="#2A2E39" />
        <Controls className="bg-surfaceElevated border-border fill-textPrimary" />
      </ReactFlow>
      <div className="absolute top-4 left-4 bg-surfaceElevated border border-border p-3 rounded shadow-lg">
        <h3 className="text-xs font-mono text-textPrimary uppercase tracking-wider mb-2">Graph Legends</h3>
        <div className="space-y-2 text-xs font-mono text-textSecondary">
          <div className="flex items-center"><div className="w-3 h-3 rounded-full border border-border bg-surface mr-2"></div> Person</div>
          <div className="flex items-center"><div className="w-3 h-3 border border-accent bg-surface mr-2"></div> Case/FIR</div>
          <div className="flex items-center"><div className="w-3 h-0.5 bg-warning mr-2"></div> AI Generated Link</div>
        </div>
      </div>
    </div>
  );
}
