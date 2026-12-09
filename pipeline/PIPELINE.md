# BoringTools Insta reel pipeline (style v3)

Everything needed to make a reel lives here. Needs Python 3 with Pillow + numpy, and ffmpeg.

## Layout
- `kit/`: render library (`mg.py`, `reels_lib.py`, `b2lib.py`), sound effects (`sfx.py`, `audio_four.py`), `mixmux.sh`
- `fonts/`: Inter fonts (SIL Open Font License)
- `screenshots/`: tool screenshots from boringtoolsai.com (map below)
- `reels/`: one script per reel (`reel_<name>.py`) and its sound bed (`audio_b2.py` holds the beds for the 9-10 Dec batch)
- `captions/`: captions already written, one `.txt` per reel

## Making one reel
Work in a scratch folder, with `PYTHONPATH=<repo>/pipeline/kit`.
1. Write a ~250 character script: the key number or claim is the first words, then 2-3 lines of detail, then
   "The BoringTools <Tool>. It's free, no signup. Link in bio." Start it with `[excited]`.
2. Generate the voice with ElevenLabs `creative_generate_speech`: model `eleven_v4`, voice `NFG5qt843uXKj4pFvR7C`,
   generations_count 1. Never retry a generation (each call spends credits). Poll `creative_get_flow_run_status`;
   its `media[].words` gives per-word start times. Download the mp3 from `media[].url`.
3. Copy the closest `reels/reel_*.py` to `reel_<name>.py` and set every time in it to the word timings
   (each word_line word gets its word's start time; counters roll during the number; `type_pill` types the tool name
   while it is spoken; `light_scene(free, signup)` uses the "free" and "signup" times; `end_card` starts at "Link").
   DUR = voice length + about 1 s. Use only real numbers that the tool's screenshot shows.
4. `python3 reel_<name>.py stills 0.5 3 6 9 12 15` writes `st_<name>.jpg`. Look at it: nothing overlapping or cut off,
   number readable in the first second, nothing below y=1570.
5. Add the reel's sound events to a bed file (copy an entry in `reels/audio_b2.py`, events at the same times) and run it
   to get `bed_<name>.wav`.
6. `python3 reel_<name>.py render v_<name>.mp4`, then `bash kit/mixmux.sh <name> voice.mp3 <DUR> <name>.mp4`.

## Screenshot map (file `page-2026-12-04T<id>.png`)
| id | tool | good crop (x0,y0,x1,y1) |
|---|---|---|
| 09-34-59-015Z, 09-35-12-686Z | CGPA Target Planner | |
| 09-36-21-678Z | CGPA planner results (7.50 to 8.50) | |
| 09-36-37-814Z, 09-36-43-541Z | Freelancer Pricing Calculator | |
| 09-36-50-721Z, 09-36-59-736Z, 09-37-06-323Z | Weight on Other Planets | (16,150,520,560) |
| 09-37-21-304Z ... 09-38-12-285Z | Text to Handwriting | |
| 09-38-26-905Z | QR Code Generator | |
| 10-38-20-861Z | Attendance Calculator (176 classes, 132 needed, 44 can miss, 11 days) | (16,380,524,580) |
| 10-38-29-328Z | PDF Merger | (36,150,504,580) |
| 10-38-35-560Z | Pomodoro Timer | (16,150,524,720) |
| 10-40-13-479Z, 10-40-19-345Z | Invoice Generator (total USD $1,410.00) | (40,220,500,560) |
| 10-40-25-434Z | GST Calculator (₹1,000 + 18% = ₹1,180) | (36,140,504,560) |
| 10-40-33-966Z | Image Compressor | (36,130,504,480) |
09- ids load with `shot()`, 10- ids with `shot10()` from `b2lib.py`.

## Voices already made (no credits needed)
ElevenLabs flow `FZI7CBMtsBmfXWdTssEw` holds finished voices for six reels whose scripts and timings are done here:
gst (session 9XuYVTqKaiqlJ8P138CE, 20.56 s), pomodoro (dFTToQqPNFjQlWghoK6W, 15.36 s), planets2 (Bxgoj8if5qJpkRFbhJZj, 17.68 s),
invoice (wMnBlM8r9bE0YhQwHk4z, 15.6 s), image (XXWe5Tu6Uxz5BemczIvo, 17.04 s), pdf (MG1SOcGjtliOnme7M7gG, 17.28 s).
Fetch them with `creative_get_flow_run_status` on that flow and those session ids. DUR per reel is in each script.
Captions: `captions/<name>.txt` (planets2 uses `planets.txt`).

## Already posted (don't repeat soon)
CGPA, students carousel, freelancers carousel, freelance pricing, QR, attendance (8 Dec), planets (old voice, 9 Dec 7:30 PM),
handwriting (old voice, 10 Dec 7:30 PM, if not removed). Check `posted.json` before picking a tool.
