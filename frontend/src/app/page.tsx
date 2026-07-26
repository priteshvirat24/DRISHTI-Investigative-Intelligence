"use client";

import { useEffect, useRef, useState } from "react";
import HeroCanvas from "@/components/landing/HeroCanvas";
import { motion, AnimatePresence } from "framer-motion";
import gsap from "gsap";
import Lenis from "@studio-freight/lenis";
import { Eye, Shield, GitMerge, Network, Clock, Cpu } from "lucide-react";
import { useRouter } from "next/navigation";

export default function LandingPage() {
  const router = useRouter();
  const [judgeModeActive, setJudgeModeActive] = useState(false);
  
  // Smooth Scroll setup
  useEffect(() => {
    const lenis = new Lenis({
      duration: 1.2,
      easing: (t) => Math.min(1, 1.001 - Math.pow(2, -10 * t)),
      orientation: 'vertical',
      gestureOrientation: 'vertical',
      smoothWheel: true,
    });
    
    function raf(time: number) {
      lenis.raf(time);
      requestAnimationFrame(raf);
    }
    requestAnimationFrame(raf);
    
    return () => lenis.destroy();
  }, []);

  // Cinematic Judge Mode Sequence
  const triggerJudgeMode = () => {
    setJudgeModeActive(true);
    
    // Stop Lenis scrolling
    document.body.style.overflow = "hidden";
    
    const tl = gsap.timeline({
      onComplete: () => {
        // After cinematic ends, route to the actual OS
        router.push("/os");
      }
    });

    // Fade out UI
    tl.to("#landing-ui", { opacity: 0, duration: 1 })
      
      // Step 1: Awakening the intelligence (simulate shader uniforms via global object if needed)
      // Since we don't have direct ref to R3F material here without context, 
      // we do camera movement and DOM text overlay.
      .to("#cinematic-text-1", { opacity: 1, duration: 2, ease: "power2.inOut" }, "+=1")
      .to("#cinematic-text-1", { opacity: 0, duration: 2, delay: 2 })
      
      .to("#cinematic-text-2", { opacity: 1, duration: 2, ease: "power2.inOut" })
      .to("#cinematic-text-2", { opacity: 0, duration: 2, delay: 3 })
      
      .to("#cinematic-text-3", { opacity: 1, duration: 2, ease: "power2.inOut" })
      .to("#cinematic-text-3", { opacity: 0, duration: 2, delay: 3 })
      
      // Climax
      .to("#cinematic-climax", { opacity: 1, scale: 1, duration: 3, ease: "expo.out" }, "+=2")
      .to("#cinematic-climax", { opacity: 0, duration: 2, delay: 4 });
  };

  return (
    <main className="relative min-h-screen bg-background overflow-x-hidden selection:bg-accent selection:text-white text-textPrimary font-sans">
      
      {/* 3D Background */}
      <div className="fixed inset-0 z-0">
        <HeroCanvas />
      </div>

      {/* Cinematic Overlays (Hidden during normal scroll) */}
      <AnimatePresence>
        {judgeModeActive && (
          <motion.div 
            initial={{ opacity: 0 }} 
            animate={{ opacity: 1 }} 
            className="fixed inset-0 z-50 pointer-events-none flex items-center justify-center bg-background/80 backdrop-blur-sm"
          >
            <div className="text-center absolute" id="cinematic-text-1" style={{opacity: 0}}>
              <p className="text-2xl font-mono text-textSecondary tracking-widest">Every investigation begins with fragments.</p>
            </div>
            <div className="text-center absolute" id="cinematic-text-2" style={{opacity: 0}}>
              <p className="text-2xl font-mono text-textSecondary tracking-widest">No single record tells the full story.</p>
            </div>
            <div className="text-center absolute" id="cinematic-text-3" style={{opacity: 0}}>
              <p className="text-2xl font-mono text-accent tracking-widest">Intelligence connects what humans cannot.</p>
            </div>
            
            <div className="text-center absolute transform scale-90" id="cinematic-climax" style={{opacity: 0}}>
              <h1 className="text-6xl md:text-8xl font-bold tracking-tighter text-white mb-6">The Evidence<br/>Already Exists.</h1>
              <p className="text-2xl font-mono text-accent">DRISHTI Finds What Nobody Asked For.</p>
            </div>
          </motion.div>
        )}
      </AnimatePresence>

      {/* Main Landing UI */}
      <div id="landing-ui" className={`relative z-10 ${judgeModeActive ? 'pointer-events-none' : ''}`}>
        
        {/* HERO SECTION */}
        <section className="min-h-screen flex flex-col justify-center px-8 md:px-24">
          <motion.div 
            initial={{ opacity: 0, y: 30 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 1.5, ease: "easeOut" }}
            className="max-w-4xl"
          >
            <h1 className="text-6xl md:text-8xl font-bold tracking-tighter text-white leading-[1.1] mb-6 drop-shadow-2xl">
              See Beyond <span className="text-transparent bg-clip-text bg-gradient-to-r from-accent to-accentHover">Search.</span>
            </h1>
            <p className="text-xl md:text-2xl text-textSecondary font-mono max-w-2xl mb-12 leading-relaxed">
              DRISHTI is an evidence-centered intelligence OS that continuously discovers hidden criminal networks, duplicate identities, and serial patterns.
            </p>
            
            <div className="flex items-center gap-6">
              <button 
                onClick={triggerJudgeMode}
                className="group relative px-8 py-4 bg-accent text-background font-bold tracking-wide uppercase text-sm rounded-full overflow-hidden transition-transform hover:scale-105 active:scale-95"
              >
                <div className="absolute inset-0 bg-white/20 translate-y-full group-hover:translate-y-0 transition-transform duration-300 ease-out"></div>
                <span className="relative flex items-center gap-2">
                  <Eye className="w-5 h-5" />
                  Experience DRISHTI
                </span>
              </button>
              
              <a href="#architecture" className="text-textSecondary hover:text-white font-mono text-sm uppercase tracking-widest transition-colors">
                Explore Architecture
              </a>
            </div>
          </motion.div>
        </section>

        {/* CORE ENGINES SECTION */}
        <section className="min-h-screen py-32 px-8 md:px-24 bg-gradient-to-b from-transparent to-surface/90 backdrop-blur-sm">
          <div className="max-w-7xl mx-auto">
            <h2 className="text-4xl md:text-6xl font-bold mb-24">The Intelligence Pipeline</h2>
            
            <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
              {/* Card 1 */}
              <div className="bg-surfaceElevated/50 border border-border rounded-2xl p-8 hover:bg-surfaceElevated transition-colors">
                <Network className="w-10 h-10 text-accent mb-6" />
                <h3 className="text-2xl font-semibold mb-4">Identity Resolution</h3>
                <p className="text-textSecondary leading-relaxed">Phonetic fuzzy matching and partial PII linking unmasks aliases across disconnected FIRs automatically.</p>
              </div>
              
              {/* Card 2 */}
              <div className="bg-surfaceElevated/50 border border-border rounded-2xl p-8 hover:bg-surfaceElevated transition-colors">
                <Cpu className="w-10 h-10 text-accent mb-6" />
                <h3 className="text-2xl font-semibold mb-4">Crime DNA Vectors</h3>
                <p className="text-textSecondary leading-relaxed">Modus Operandi narratives are embedded into pgvector, instantly linking similar behavioral patterns across districts.</p>
              </div>
              
              {/* Card 3 */}
              <div className="bg-surfaceElevated/50 border border-border rounded-2xl p-8 hover:bg-surfaceElevated transition-colors">
                <Clock className="w-10 h-10 text-accent mb-6" />
                <h3 className="text-2xl font-semibold mb-4">Contradiction Engine</h3>
                <p className="text-textSecondary leading-relaxed">Spatial-temporal reasoning detects impossible timelines and conflicting witness statements without human intervention.</p>
              </div>
            </div>
          </div>
        </section>

        {/* ARCHITECTURE SECTION */}
        <section id="architecture" className="min-h-screen py-32 px-8 md:px-24 bg-surface relative">
          <div className="max-w-4xl mx-auto text-center mb-24">
            <h2 className="text-4xl md:text-6xl font-bold mb-6">Built for the Enterprise.</h2>
            <p className="text-xl text-textSecondary">A highly distributed dual-database architecture ensuring strict evidence grounding.</p>
          </div>
          
          <div className="max-w-5xl mx-auto border border-border rounded-3xl overflow-hidden bg-background p-12">
            <div className="flex flex-col md:flex-row items-center justify-between gap-12">
              <div className="flex-1 space-y-8">
                <div className="flex items-start gap-4">
                  <Shield className="w-8 h-8 text-accent mt-1" />
                  <div>
                    <h4 className="text-xl font-bold mb-2">Neo4j Graph Store</h4>
                    <p className="text-textSecondary">Traverses deep networks to find hidden connections between suspects, vehicles, and locations.</p>
                  </div>
                </div>
                <div className="flex items-start gap-4">
                  <GitMerge className="w-8 h-8 text-accent mt-1" />
                  <div>
                    <h4 className="text-xl font-bold mb-2">pgvector Semantic Search</h4>
                    <p className="text-textSecondary">Vectorizes narrative intelligence to find conceptually similar crimes that lack exact keyword matches.</p>
                  </div>
                </div>
              </div>
              <div className="flex-1 border-l border-border pl-12">
                <h3 className="text-3xl font-mono text-white mb-6 tracking-tight">Zero Hallucinations.</h3>
                <p className="text-lg text-textSecondary leading-relaxed mb-8">
                  The LLM is explicitly barred from acting as a detective. Every hypothesis generated by DRISHTI includes a strict Reasoning Chain and precise Evidence Citations.
                </p>
                <button 
                  onClick={triggerJudgeMode}
                  className="text-accent font-mono uppercase tracking-widest text-sm hover:text-white transition-colors"
                >
                  Start Demonstration &rarr;
                </button>
              </div>
            </div>
          </div>
        </section>

        {/* FOOTER */}
        <footer className="py-12 px-8 text-center text-textSecondary border-t border-border bg-background">
          <p className="font-mono text-sm uppercase tracking-widest">DRISHTI &copy; 2026 Karnataka State Police Datathon</p>
        </footer>
      </div>
    </main>
  );
}
