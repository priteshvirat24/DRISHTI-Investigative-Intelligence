"use client";

import { useState } from 'react';
import Map, { NavigationControl, Marker } from 'react-map-gl/maplibre';
import 'maplibre-gl/dist/maplibre-gl.css';

// Using a standard dark style for MapLibre
const mapStyle = "https://basemaps.cartocdn.com/gl/dark-matter-gl-style/style.json";

const mockCrimes = [
  { id: '1', longitude: 77.5946, latitude: 12.9716, type: 'BURGLARY', date: '2026-07-25' },
  { id: '2', longitude: 77.6411, latitude: 12.9719, type: 'BURGLARY', date: '2026-07-26' },
  { id: '3', longitude: 77.5806, latitude: 12.9352, type: 'THEFT', date: '2026-07-26' },
];

export default function CrimeMap() {
  const [viewState, setViewState] = useState({
    longitude: 77.5946,
    latitude: 12.9716,
    zoom: 11
  });

  return (
    <div className="w-full h-full border border-border rounded-lg overflow-hidden relative">
      <Map
        {...viewState}
        onMove={evt => setViewState(evt.viewState)}
        mapStyle={mapStyle}
        style={{ width: '100%', height: '100%' }}
      >
        <NavigationControl position="top-right" />
        
        {mockCrimes.map(crime => (
          <Marker 
            key={crime.id} 
            longitude={crime.longitude} 
            latitude={crime.latitude} 
            anchor="bottom"
          >
            <div className="w-4 h-4 bg-hypothesis rounded-full border-2 border-background shadow-[0_0_10px_rgba(139,92,246,0.8)] cursor-pointer hover:scale-125 transition-transform" 
                 title={`${crime.type} on ${crime.date}`} />
          </Marker>
        ))}
      </Map>
      
      {/* Overlay UI */}
      <div className="absolute top-4 left-4 bg-surfaceElevated border border-border p-3 rounded shadow-lg">
        <h3 className="text-xs font-mono text-textPrimary uppercase tracking-wider mb-2">Map Filters</h3>
        <div className="space-y-2 text-sm text-textSecondary">
          <label className="flex items-center space-x-2">
            <input type="checkbox" defaultChecked className="rounded border-border bg-background text-accent" />
            <span>Burglary</span>
          </label>
          <label className="flex items-center space-x-2">
            <input type="checkbox" defaultChecked className="rounded border-border bg-background text-accent" />
            <span>Theft</span>
          </label>
          <label className="flex items-center space-x-2">
            <input type="checkbox" className="rounded border-border bg-background text-accent" />
            <span>Assault</span>
          </label>
        </div>
      </div>
    </div>
  );
}
