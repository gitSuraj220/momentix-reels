# Momentix by Suraj — reel engine

This repo holds everything for the Momentix by Suraj Hinglish Shorts/Reels channel (YouTube, Instagram, Facebook).
Suraj gives all orders in one chat. At the start of a session, read these two skills:

- `.claude/skills/momentix-reels/SKILL.md` — channel rules, SEO-first titles/descriptions, upload + scheduling flow.
- `.claude/skills/momentix-reels/links.md` — current website links for descriptions, captions and DMs.
- `.claude/skills/video-script/SKILL.md` — ideas + scripts from analytics; its profile is `video-script/profile.md` (use instead of ~/.video-script/profile.md).
- `.claude/skills/animated-video/SKILL.md` — Remotion animation pipeline (from cstack by Charles Zheng, MIT).
- `.claude/skills/cinema-skill/SKILL.md` — cinematic 3D shots in Blender from an approved Higgsfield reference frame (use for /cinema-skill or premium 3D b-roll, e.g. the ATM video). Needs a Blender connector; renders run on Suraj's Mac.

## Layout
- `engine/` — HTML/SVG → Playwright render scripts, `audio_lib.py` SFX synth, align/mix/cover scripts, Poppins fonts.
- `characters/momo/` — Momo (glass bulb head, navy hoodie) sheets and cutouts. Bunty: curly hair, black tee, joggers.
- `projects/<reel>/` — one folder per reel: `reel.html` (or Remotion src), render/sfx scripts, timeline/cues, cover.

## Standing rules (short)
- Quality over quantity, premium animation, save credits (code animation first, Higgsfield only for key shots).
- Export 1080×1920, 30 fps, 8–12 Mbps. Something moves every 0.5 s.
- Money content: "Sirf jaankari ke liye" in description + caption. No real-person caricatures, no trademark logos.
- IG captions never name Suraj or the YouTube channel.
- YouTube title: proper English (Suraj, 4 Nov 2026) — starts with the exact English search phrase, then an English hook. Description/caption can stay Hinglish (matches the voice).
- Broad titles for Shorts (Suraj, 27 Dec 2026): title the Short by the big search topic, not the single question or chapter inside it. Pattern: "Class 10 Maths Most Important MCQ for Board Exam 2027: <hook>", not "Probability Class 10 Dice Questions".
- Suraj uploads videos himself; Claude fills details and schedules (6 PM IST default). Never type passwords.
- YouTube monetization guard (inauthentic content, Jul 2026): every video needs original input (own data/twist), unique hook + metadata; AI voice is fine but never present it or any character as an expert/advisor; no realistic AI humans on finance/health; no fear-bait. Details: momentix-reels SKILL.md §8a.
- SFX variety (Suraj, 9 Dec 2026): never reuse one sound for every cue. Give each kind of moment its own sound (page fan, stamp, chip pop, draw-on, typing, zoom, reveal), and vary repeats of the same kind (2-4 different takes/pitches from the bank, rotated). Pick from different earshot bank families (ui_pop, knock, mallet, shutter, swish, whoosh_fast, cut_hit, drip, glitch) instead of one pop/whoosh everywhere.
- Animation tools (Suraj, 18 Dec 2026): for maths videos use Manim for calculus/graphs/equation transforms (area under curve, by parts, rewriting steps) and react-three-fiber for 3D Geometry/Vectors (lines, planes, angles in space); keep the current HTML engine for the paper-solving flow (paper crop, step marks, traps). Lemo-Opuscar chalkboard style: rejected ("not looking good") — don't use. Librosa (`engine/beats.py`) only for music-led Shorts. Reference clips + code: `projects/tool-tests/`.
- No section-switch SFX (Suraj, 20 Dec 2026): no whoosh/hit/sweep sound when a new section or chapter starts — "irritating". Sounds only on on-screen actions inside a section. Long videos: voice + SFX only, no music unless asked. Evergreen long videos: no exam dates / "X din" countdowns.
- Don't commit MP4/WAV renders (see .gitignore); finished videos go to ~/Downloads/<Project>/ on Suraj's Mac.
- One-world 3D teaching style (reference from Suraj, 27 Dec 2026: Fluence boat/stream Short; learn the method, never copy its scene, look or lines). For concept or word problems: `.claude/skills/momentix-reels/one-world-3d.md`.
- Instagram auto-DMs (Suraj, 29 Dec 2026): always add the follow gate (person must follow first, onFailure "stop"), and put the subject's crash course link in the same DM as the free PDF (link in the text + button). SuperProfile allows one active "next post" automation at a time.
- Video edit desk (Suraj, 29 Dec 2026): he reviews every finished video on one private page, artifact slug 9f0498dc-f8b1-4cd4-8a34-d1d316a47f48 (code: `engine/review/`). After each final render: make a 720p copy under 25 MB (scale=720:-2, crf 25, maxrate 2600k), run `python3 engine/review/add.py <id>-v<N> "<title>, version N" copy.mp4 timeline.json yt|ig`, then publish_files (patch) videos.json + `v/<id>.mp4` with the live base_version; remove versions he no longer needs. When he writes "edits done": db_query `notes` where video == id and status == open (t = seconds, x/y = % spot on the frame), fix all, render the next version, add it to the desk, set each note to status "fixed" with a short `reply`. `reviews/<id>`.state is sent or approved. Never edit or delete his note text. Send edits (Suraj, 29 Dec 2026) should start the work without a chat message: the button posts to Claude through the page's comments (proven 29 Dec 2026: it reached the production chat directly, so no send_later checks are needed). Set state working when starting, asking when a question is open, ready when the next version is up. Doubts: write the question in that note's `ask` field (he answers in `answer`), and also ask in chat; continue with the clear edits meanwhile.
- Green board style (Suraj, 29 Dec 2026, Class 10 Science Top 30): `projects/c10-science-top30/film/board.js`. Dark green board, white chalk, moving chalk, 3D objects beside the solution, big "CBSE <year>" on the pinned paper, red chalk Galti box, final answer glows 2 s. Never add a scratching or writing sound ("irritating"): only a quiet soft tap when a new line starts. Formulas in orange chalk with a white label in brackets after them, e.g. (Lens formula). Rich, varied SFX on every on-screen action (table in `film/audio.py`). Text and solutions must never leave the board or the screen: `check()` in board.js runs before each render and stops it.
