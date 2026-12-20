// Maths 80/80: two react-three-fiber clips, frame-stepped by window.renderAt(t). ?s=vec (parallelogram) | ?s=img (image of a point in a line)
import React, { useRef } from 'react';
import { createRoot } from 'react-dom/client';
import { Canvas, useThree, useFrame } from '@react-three/fiber';
import { Line, Text, Grid } from '@react-three/drei';
import * as THREE from 'three';

const Y = '#ffd23f', B = '#5cc8ff', G = '#3ee07a', PK = '#ff6fae', C = '#3ff0ff', MUT = '#8fa3cf', BG = '#081430';
const SCN = new URLSearchParams(location.search).get('s') || 'vec';
let T = 0;
const ease = x => 1 - Math.pow(1 - Math.min(1, Math.max(0, x)), 3);
const S = 0.62;
const sc = p => [p[0] * S, p[2] * S, -p[1] * S]; // maths (x,y,z) -> three (x, z up, -y)
const lerp = (a, b, k) => a.map((v, i) => v + (b[i] - v) * k);

function Seg({ a, b, color, t0, dur = 1, w = 8, dashed = false }) {
  const ref = useRef();
  useFrame(() => { const k = ease((T - t0) / dur); const e = lerp(a, b, Math.max(1e-3, k)); ref.current.geometry.setPositions([...sc(a), ...sc(e)]); ref.current.visible = T > t0; if (dashed) ref.current.computeLineDistances() });
  return <Line ref={ref} points={[[0, 0, 0], [0, 0, 1e-3]]} color={color} lineWidth={w} dashed={dashed} dashSize={.12} gapSize={.08} />;
}
function Arrow({ a, b, color, t0 }) { // segment + cone head
  const head = useRef();
  const dir = new THREE.Vector3(...sc(b)).sub(new THREE.Vector3(...sc(a))).normalize();
  const q = new THREE.Quaternion().setFromUnitVectors(new THREE.Vector3(0, 1, 0), dir);
  useFrame(() => { const k = ease((T - t0) / 1); head.current.position.set(...sc(lerp(a, b, Math.max(1e-3, k)))); head.current.visible = T > t0 + .05; head.current.scale.setScalar(Math.min(1, k * 3)) });
  return <><Seg a={a} b={b} color={color} t0={t0} /><mesh ref={head} quaternion={q}><coneGeometry args={[.11, .3, 24]} /><meshBasicMaterial color={color} /></mesh></>;
}
function Dot({ p, color, t0, r = .12 }) {
  const ref = useRef(), ring = useRef();
  useFrame(() => { const k = ease((T - t0) / .35); ref.current.scale.setScalar(Math.max(1e-3, k)); const ph = ((T - t0) % 1.4) / 1.4; ring.current.scale.setScalar(1 + 2.2 * ph); ring.current.material.opacity = T > t0 ? .55 * (1 - ph) : 0; ring.current.quaternion.copy(cam.quaternion) });
  const cam = useThree(s => s.camera);
  return <group position={sc(p)}><mesh ref={ref}><sphereGeometry args={[r, 32, 32]} /><meshBasicMaterial color={color} /></mesh>
    <mesh ref={ring}><ringGeometry args={[r * 1.3, r * 1.6, 48]} /><meshBasicMaterial color={color} transparent side={THREE.DoubleSide} /></mesh></group>;
}
function Label({ p, text, color, t0, size = .3, off = [0, .35, 0] }) {
  const ref = useRef(); const cam = useThree(s => s.camera);
  useFrame(() => { ref.current.quaternion.copy(cam.quaternion); ref.current.fillOpacity = ease((T - t0) / .4); ref.current.outlineOpacity = ref.current.fillOpacity; ref.current.visible = T > t0 });
  const q = sc(p).map((v, i) => v + off[i]);
  return <Text ref={ref} font="fonts/Poppins-Bold.ttf" position={q} fontSize={size} color={color} anchorX="center" anchorY="middle" outlineWidth={.014} outlineColor={BG}>{text}</Text>;
}
function Fill({ pts, color, t0 }) {
  const ref = useRef();
  const g = new THREE.BufferGeometry(); const v = pts.map(sc);
  g.setAttribute('position', new THREE.Float32BufferAttribute([...v[0], ...v[1], ...v[2], ...v[0], ...v[2], ...v[3]], 3));
  useFrame(() => { ref.current.material.opacity = .32 * ease((T - t0) / .8); ref.current.visible = T > t0 });
  return <mesh ref={ref} geometry={g}><meshBasicMaterial color={color} transparent side={THREE.DoubleSide} depthWrite={false} /></mesh>;
}
function Axes({ L = 4 }) {
  const ax = [[[-L, 0, 0], [L, 0, 0], 'x'], [[0, -L, 0], [L, 0, 0].map((v, i) => [0, L, 0][i]), 'y'], [[0, 0, -1], [0, 0, L], 'z']];
  return <>{ax.map(([a, b, n]) => <group key={n}><Line points={[sc(a), sc(b)]} color={MUT} lineWidth={2} transparent opacity={.55} />
    <Label p={b.map(v => v * 1.07)} text={n} color={MUT} t0={0} size={.26} off={[0, 0, 0]} /></group>)}</>;
}
function Rig({ target, r0 = 9, a0 = -.8, spin = .3, h = 3.4 }) {
  const cam = useThree(s => s.camera);
  useFrame(() => { const a = a0 + spin * T / 9, r = r0 - .8 * ease(T / 9); const c = sc(target); cam.position.set(c[0] + r * Math.cos(a), c[1] + h, c[2] + r * Math.sin(a)); cam.lookAt(c[0], c[1], c[2]) });
  return null;
}
function Vec() { // 2026 Q24: a = 3i - 2j + 2k, b = i + 2k
  const O = [0, 0, 0], a = [3, -2, 2], b = [1, 0, 2], ab = [4, -2, 4];
  return <>
    <Rig target={[2, -1, 2]} r0={8.2} a0={-1.1} spin={.45} />
    <Axes L={4.2} />
    <Arrow a={O} b={a} color={B} t0={.3} /><Label p={a} text="a" color={B} t0={1} size={.42} />
    <Arrow a={O} b={b} color={G} t0={1.2} /><Label p={b} text="b" color={G} t0={1.9} size={.42} />
    <Seg a={a} b={ab} color={B} t0={2.1} w={4} dashed /><Seg a={b} b={ab} color={G} t0={2.1} w={4} dashed />
    <Fill pts={[O, a, ab, b]} color={C} t0={2.4} />
    <Arrow a={O} b={ab} color={Y} t0={3.4} /><Label p={ab} text="d1 = a + b" color={Y} t0={4.2} size={.36} />
    <Arrow a={b} b={a} color={PK} t0={4.6} /><Label p={lerp(b, a, .5)} text="d2 = a - b" color={PK} t0={5.4} size={.36} off={[0, -.4, 0]} />
  </>;
}
function Img() { // 2025 Q34: A(1,6,3), line x = (y-1)/2 = (z-2)/3 -> foot M(1,3,5), image A'(1,0,7)
  const P0 = [-1.2, 1 - 2.4, 2 - 3.6], P1 = [2.2, 1 + 4.4, 2 + 6.6], A = [1, 6, 3], M = [1, 3, 5], A2 = [1, 0, 7];
  return <>
    <Rig target={M} r0={10.5} a0={-.5} spin={.5} h={2.6} />
    <Axes L={5} />
    <Seg a={P0} b={P1} color={C} t0={.3} dur={1.3} w={7} /><Label p={P1} text="L" color={C} t0={1.4} size={.4} />
    <Dot p={A} color={B} t0={1.4} /><Label p={A} text="A (1, 6, 3)" color={B} t0={1.6} size={.32} />
    <Seg a={A} b={M} color={Y} t0={2.6} dur={1} w={5} dashed />
    <Dot p={M} color={Y} t0={3.5} r={.1} /><Label p={M} text="M (1, 3, 5)  foot" color={Y} t0={3.7} size={.3} off={[.95, .3, 0]} />
    <Seg a={M} b={A2} color={PK} t0={4.8} dur={1} w={5} dashed />
    <Dot p={A2} color={PK} t0={5.7} /><Label p={A2} text="A' (1, 0, 7)" color={PK} t0={5.9} size={.32} />
  </>;
}
let invalidate;
function Grab() { invalidate = useThree(s => s.invalidate); return null }
function Scene() { return <><color attach="background" args={[BG]} />
  <Grid position={[0, -.6, 0]} args={[14, 14]} cellColor="#16295a" sectionColor="#223c7a" fadeDistance={16} infiniteGrid />
  {SCN === 'vec' ? <Vec /> : <Img />}<Grab /></> }
createRoot(document.getElementById('root')).render(<Canvas frameloop="demand" gl={{ preserveDrawingBuffer: true, antialias: true }} dpr={1} camera={{ fov: 38 }}><Scene /></Canvas>);
window.renderAt = async t => { T = t; invalidate && invalidate(); await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(r))) };
window.READY = false; setTimeout(() => { window.READY = true }, 2000);
