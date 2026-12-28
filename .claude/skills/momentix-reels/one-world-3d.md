# One-world 3D teaching style (learned 27 Dec 2026 from a 2:56 vertical reference)
Method only. Never copy the reference's river, boat, ghat, board design, characters or lines.

Measured: 176 s, about 11 shots, average 16 s a shot, camera drifting all the time; 720x1280, 30 fps, -14 LUFS.

1. ONE 3D world for the whole video. The object in the question IS the scene. Change camera angle, not the place.
2. Concept before question: about 1 minute of meaning with easy numbers (10+5, 10-5, 5-5=0), then the real question.
3. Word meaning first: translate the hard English term in one chip (English = Hindi).
4. Daily-life line for each idea, plus one funny extreme case (full effort, zero progress).
5. Fixed colour code from first second to last: one colour per quantity, same in 3D arrows, chips and equations.
6. Numbers live on the object (labels and arrows in 3D), then move to the equation card.
7. Text is tiny: 2 to 5 words per chip, at most 2 or 3 chips, top third. No full captions.
8. Question on a paper card, key words highlighted as they are spoken.
9. Equation card: one line written at a time, in step with the voice; world keeps moving below it.
10. Stop at the trap ("cross-multiply? ruko"), say why, then go on.
11. Verify the answer on screen.
12. Last 5 s: one full-solution card with screenshot corners, then a question for comments.

Where we do better: 1080x1920, bigger equation text, faster first 3 s, brighter contrast, our SFX rules, real PYQ source on screen.
Tools: react-three-fiber/three.js for the world, HTML layer for chips and cards (see c10-mcq-dice-short/dice.js).

## Built with this: Class 10 Electricity (27 Dec 2026), projects/c10-electricity-long
Suraj approved this look ("okay this is great"). Reuse it for chapter one-shots.
- film/mkcore.py (city, materials, lens) -> core.js; engine.js (camera keys, sets that rise from the plaza, flows, dials, bulbs, glass cards, rich maths text); a/b/c.js = scenes timed to words; audio.py = voice + SFX.
- Order: make_vo.py -> ElevenLabs clone -> align.py (timeline.json) -> film/b.sh -> film/snap.py (stills) -> audio.py -> GPU render.
- GPU render on Suraj's Mac: open example.com in Chrome, add a file input, upload build/gpu (film.js, gpu.js, small.json, fuse.mp4; 3.8 MB limit per call), GO(files), SHEET([...]) to look, RENDER(0,F.END,name). 9:42 at 1080p takes about 5 min (this workspace alone: about 12 h). Chrome asks once to allow the download. Then ffmpeg in device_bash joins video + mix.m4a without re-encoding.
- Lessons: clamp pow(1-d) and keep the NaN guard (black boxes); whites must stay under the bloom level; show a card only when its first line starts; use the script l (ℓ) for length; keep copper noise low or it looks burning.

## Vertical version for Shorts (29 Dec 2026): projects/c10-electricity-traps-short
- film/mk.py makes vertical copies of the long film's core.js/engine.js; main.js has hard-cut shots (`shot(time, station, from, to)`), 3D letters (T3), GALAT stamp, comment box. 34 s, 30 shots, new shot about every 1.2 s.
- Same main cut for YouTube and Instagram, only the ending changes (window.VER yt/ig). GPU render about 14 s each.
- Keep big text at y 330-620, extra text at y 1250-1400 (Shorts buttons cover the rest). Aim the camera above the object so it sits below the text.
