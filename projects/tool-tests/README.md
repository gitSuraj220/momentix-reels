# Tool tests (18 Dec 2026) — same maths, four engines

| Clip | Tool | File | Render cost |
|---|---|---|---|
| Q10 area | current HTML engine | ../c12-maths-2026-paper | already in video |
| Q10 area | Manim 0.22 (pip `manim`, needs libpango1.0-dev) | `q10_manim.py` → `manim -q h --fps 30 -r 1920,1080 q10_manim.py Q10` | ~40 s |
| Q35 3D lines | react-three-fiber + drei (npm, bundled with esbuild) | `q35_r3f.jsx`, `q35.html`, `film3d.py` | ~25 s |
| Q7 trap | Lemo-Opuscar Chalkboard style (clone at /home/claude/ext/lemo-opuscar, MIT code) | `chalkboard_q7/film.js` → copy over `films/c12-q7/js/film.js` in a copy of `styles/chalkboard/demo`, film with `engine/film_page.py` | ~60 s |

Beat finder for music-led Shorts: `engine/beats.py` (librosa). Lemo notes: EMS chalk fonts come from GitHub mirror svenhb/GRBL-Plotter (gitlab blocked); EMS has no π ² ½ → ✓ glyphs, write them as ASCII or draw strokes.
