"use client";

import { Canvas, useFrame } from "@react-three/fiber";
import { useMemo, useRef, useEffect } from "react";
import * as THREE from "three";
import { OrbitControls } from "@react-three/drei";
import gsap from "gsap";

const NUM_NODES = 2000;

// Custom Shader for the "Awakening Glow"
const nodeShaderMaterial = new THREE.ShaderMaterial({
  uniforms: {
    uTime: { value: 0 },
    uColorIdle: { value: new THREE.Color("#10243A") }, // Surface color
    uColorAwake: { value: new THREE.Color("#33D17A") }, // Emerald Accent
    uAwakenProgress: { value: 0.0 }
  },
  vertexShader: `
    attribute float aRandom;
    varying float vRandom;
    void main() {
      vRandom = aRandom;
      vec4 mvPosition = modelViewMatrix * instanceMatrix * vec4(position, 1.0);
      gl_Position = projectionMatrix * mvPosition;
    }
  `,
  fragmentShader: `
    uniform float uTime;
    uniform vec3 uColorIdle;
    uniform vec3 uColorAwake;
    uniform float uAwakenProgress;
    varying float vRandom;
    
    void main() {
      // Subtle pulse based on time and random offset
      float pulse = (sin(uTime * 2.0 + vRandom * 100.0) + 1.0) * 0.5;
      
      // Mix between idle and awake based on global awaken progress
      vec3 finalColor = mix(uColorIdle, uColorAwake, uAwakenProgress * pulse);
      
      // Make it a glowing sphere (fade edges)
      vec2 coord = gl_PointCoord - vec2(0.5);
      float dist = length(coord);
      if(dist > 0.5) discard;
      
      gl_FragColor = vec4(finalColor, 1.0 - (dist * 2.0));
    }
  `,
  transparent: true,
  depthWrite: false,
});

function Constellation() {
  const meshRef = useRef<THREE.InstancedMesh>(null);
  
  // Generate random positions
  const dummy = useMemo(() => new THREE.Object3D(), []);
  const randoms = useMemo(() => new Float32Array(NUM_NODES), []);
  
  useEffect(() => {
    if (!meshRef.current) return;
    
    for (let i = 0; i < NUM_NODES; i++) {
      // Distribute in a wide galaxy/sphere
      const radius = 50 + Math.random() * 150;
      const theta = Math.random() * 2 * Math.PI;
      const phi = Math.acos((Math.random() * 2) - 1);
      
      const x = radius * Math.sin(phi) * Math.cos(theta);
      const y = radius * Math.sin(phi) * Math.sin(theta);
      const z = radius * Math.cos(phi);
      
      dummy.position.set(x, y, z);
      dummy.updateMatrix();
      meshRef.current.setMatrixAt(i, dummy.matrix);
      
      randoms[i] = Math.random();
    }
    
    meshRef.current.instanceMatrix.needsUpdate = true;
    
    // Bind the random attribute to the geometry for the shader pulse
    meshRef.current.geometry.setAttribute('aRandom', new THREE.InstancedBufferAttribute(randoms, 1));
  }, [dummy, randoms]);

  // Update shader time
  useFrame((state) => {
    if (nodeShaderMaterial) {
      nodeShaderMaterial.uniforms.uTime.value = state.clock.elapsedTime;
    }
    if (meshRef.current) {
      // Gentle rotation of the entire constellation
      meshRef.current.rotation.y = state.clock.elapsedTime * 0.02;
    }
  });

  return (
    <instancedMesh ref={meshRef} args={[undefined, undefined, NUM_NODES]}>
      <sphereGeometry args={[0.5, 16, 16]} />
      <primitive object={nodeShaderMaterial} attach="material" />
    </instancedMesh>
  );
}

export default function HeroCanvas() {
  return (
    <div className="absolute inset-0 w-full h-full -z-10 bg-background pointer-events-none">
      <Canvas camera={{ position: [0, 0, 100], fov: 60 }}>
        <fog attach="fog" args={['#081522', 50, 250]} />
        <ambientLight intensity={0.1} />
        <Constellation />
        {/* We disable orbit controls zoom to keep it cinematic */}
        <OrbitControls enableZoom={false} enablePan={false} autoRotate autoRotateSpeed={0.5} />
      </Canvas>
    </div>
  );
}
