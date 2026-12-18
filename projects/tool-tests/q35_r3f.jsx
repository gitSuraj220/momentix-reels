// Same-prompt test: Q35 — two lines in 3D meet at (-1,-1,-1). react-three-fiber, frame-stepped by window.renderAt(t).
import React, { useRef } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas, useThree, useFrame } from '@react-three/fiber';
import { Line, Text, Grid } from '@react-three/drei';
import * as THREE from 'three';

const Y = '#ffd23f', B = '#6cb6ff', G = '#3ee07a';
let T = 0; // scene clock (seconds), set by renderAt
const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const P = (a, d, s) => [a[0] + d[0] * s, a[1] + d[1] * s, a[2] + d[2] * s];
// L1: (1,2,3) + λ(2,3,4) ; L2: (4,1,0) + μ(5,2,1); meet at λ = μ = -1 -> (-1,-1,-1)
const L1 = { a: [1, 2, 3], d: [2, 3, 4], r: [-2.0, 0.35] }, L2 = { a: [4, 1, 0], d: [5, 2, 1], r: [-1.9, 0.25] };
const S = 0.55; // world scale
const sc = p => [p[0] * S, p[2] * S, -p[1] * S]; // maths (x,y,z) -> three (x, z up, -y)

function GrowLine({ L, color, t0 }) {
  const ref = useRef();
  useFrame(() => {
    const k = ease((T - t0) / 1.6), [r0, r1] = L.r, end = r0 + (r1 - r0) * k;
    ref.current.geometry.setPositions([...sc(P(L.a, L.d, r0)), ...sc(P(L.a, L.d, Math.max(r0 + 1e-3, end)))]);
    ref.current.visible = T > t0;
  });
  return <Line ref={ref} points={[[0, 0, 0], [0, 0, 1e-3]]} color={color} lineWidth={10} />;
}
function Dot() {
  const ref = useRef(), ring = useRef();
  useFrame(() => { const k = ease((T - 4.2) / .4); ref.current.scale.setScalar(Math.max(1e-3, k)); ring.current.scale.setScalar(1 + 2.5 * ((T - 4.2) % 1.2)); ring.current.material.opacity = T > 4.2 ? .6 * (1 - ((T - 4.2) % 1.2) / 1.2) : 0 });
  const p = sc([-1, -1, -1]);
  return <group position={p}><mesh ref={ref}><sphereGeometry args={[.13, 32, 32]} /><meshBasicMaterial color={Y} /></mesh>
    <mesh ref={ring}><ringGeometry args={[.16, .2, 48]} /><meshBasicMaterial color={Y} transparent side={THREE.DoubleSide} /></mesh></group>;
}
function Label({ pos, text, color, t0, size = .32 }) {
  const ref = useRef(); const cam = useThree(s => s.camera);
  useFrame(() => { ref.current.quaternion.copy(cam.quaternion); ref.current.fillOpacity = ease((T - t0) / .4); ref.current.visible = T > t0 });
  return <Text ref={ref} font="fonts/Poppins-Bold.ttf" position={pos} fontSize={size} color={color} anchorX="center" anchorY="middle" outlineWidth={.012} outlineColor="#0b1630">{text}</Text>;
}
function Rig() {
  const cam = useThree(s => s.camera);
  useFrame(() => { const a = -0.9 + 0.35 * T / 7; const r = 10.5 - 2.5 * ease((T - 4) / 2.5);
    const c = sc([-1, -1, -1]).map((v, i) => v * ease((T - 4) / 2.5));
    cam.position.set(c[0] + r * Math.cos(a), c[1] + 3.2, c[2] + r * Math.sin(a)); cam.lookAt(c[0] + 1.2, c[1] - .2, c[2]) });
  return null;
}
function Axes() {
  const ax = [[[-4, 0, 0], [4, 0, 0], 'x'], [[0, -4, 0], [0, 4, 0], 'y'], [[0, 0, -3], [0, 0, 4], 'z']];
  return <>{ax.map(([a, b, n]) => <group key={n}><Line points={[sc(a), sc(b)]} color="#9fb0d6" lineWidth={2} transparent opacity={.6} />
    <Label pos={sc(b.map(v => v * 1.08))} text={n} color="#9fb0d6" t0={0} size={.28} /></group>)}</>;
}
function Scene() {
  return <>
    <color attach="background" args={['#0b1630']} />
    <Grid position={[0, sc([0, 0, -3])[1], 0]} args={[12, 12]} cellColor="#1d2d5c" sectionColor="#2a3f78" fadeDistance={14} infiniteGrid />
    <Rig /><Axes />
    <GrowLine L={L1} color={B} t0={.4} /><GrowLine L={L2} color={G} t0={1.6} />
    <Dot /><Label pos={sc([-1, -1, -1]).map((v, i) => v + [0, .45, 0][i])} text="(−1, −1, −1)" color={Y} t0={4.5} size={.4} />
  </>;
}
let invalidate;
function Grab() { invalidate = useThree(s => s.invalidate); return null }
createRoot(document.getElementById('root')).render(
  <Canvas frameloop="demand" gl={{ preserveDrawingBuffer: true, antialias: true }} dpr={1} camera={{ fov: 40 }}><Scene /><Grab /></Canvas>);
const ov = [['l1', 1.2], ['l2', 2.4], ['l3', 4.6]];
window.renderAt = async t => { T = t; ov.forEach(([id, a]) => { const e = document.getElementById(id); const k = ease((t - a) / .4); e.style.opacity = k; e.style.transform = `translateX(${(1 - k) * -40}px)` }); invalidate(); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))) };
window.READY = false; setTimeout(() => { window.READY = true }, 1500);
