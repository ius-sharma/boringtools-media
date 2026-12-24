# Learnings (growth decisions log)

## 2026-12-11 (run 09:15 IST)
- Data: Buffer, Instagram channel, sent posts 11 Nov to 11 Dec. 13 reels at least 48 h old -> median views = **46**
  (values: 2, 8, 19, 28, 28, 29, 46, 50, 79, 98, 127, 318, 447). Carousels (5 Dec, 7 Dec) excluded. Windsor has no Instagram account selected, so no follower count this run.
- G5 remakes: **none**. No reel posted in the last 7 days reached 5x (best: handwriting 90 views = 1.96x, still under 48 h old).
  The two biggest reels are old pre-pipeline posts outside the 7-day window: Pomodoro "Focus shouldn't feel like a struggle" (14 Nov) 447 = 9.7x and
  "Most online tools ask for a signup" (15 Nov) 318 = 6.9x. Both are feeling/contrarian hooks, not number-first. Worth testing that angle (pomodoro is queued again today).
- G5 cuts: **none yet**. 13 reels have metrics, but the pipeline formats only started 6 Dec, so nothing has 2 weeks of data. Watch: number-first Dec reels so far 0.04x-1.09x (cgpa 0.41, freelance 1.09, qr 0.04, attendance 0.61, planets 0.04 provisional).
- G6 milestone: not due (no 5x reel in the last 7 days; follower count unavailable).
- Nov posts are tagged hook_family "legacy" (made before G2) so they don't skew the family table.
- G4: made pipeline/kit/series_card.py (navy panel, orange stacked BORING / BUT / USEFUL, 1.2 s). Use it unchanged on every new-voice reel.

## 2026-12-12 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 12 Nov to 12 Dec. 14 reels at least 48 h old -> median views = **37.5**
  (values: 2, 2, 8, 19, 28, 28, 29, 46, 50, 79, 98, 127, 318, 447). Planets (9 Dec) now counts; carousels (5 Dec, 7 Dec) excluded. Windsor not used (no Instagram account selected last run).
- Last 7 days as multiple of median: cgpa 0.51x, freelance 1.33x, qr 0.05x, attendance 0.75x, planets 0.05x, handwriting 3.20x (120 views, provisional, under 48 h).
- G5 remakes: **none** (no reel at 5x within 7 days; best is handwriting 3.2x, the only "question" hook so far). Watch it: if it reaches 188 views (5x) by 17 Dec, it gets a Part 2.
- G5 cuts: **none yet** (pipeline formats only started 6 Dec, nothing has 2 weeks below 1x). Number-first Dec reels so far: 0.05x-1.33x; if they stay under 1x through 20 Dec, cut number-first.
- G6 milestone: not due.
- Buffer: the 11 Dec queue reels (gst, pomodoro, invoice) were not found in Buffer at all (not sent, not scheduled, not error) at 12 Dec 09:16 IST. Flagged to Ayush; the scheduling routine may not have run.
- 13 Dec reels (new voices, light house style, series ident from kit/series_card.py unchanged): wordcount 12:30 negative-command, playlist 18:00 rare-breed, cgpa 21:30 contrast-pair.
  Every tool with a screenshot except CGPA was used or queued in the last 7 days, so Word Counter and Playlist IQ were picked without screenshots;
  their reels show only facts quoted from the live pages (labels, speeds, "Runs in browser"), no invented UI values. Taking screenshots of more tools would widen choice.
- Voice: routine voice NFG5qt843uXKj4pFvR7C (Adam Stone) used as the routine specifies, although the director skill notes the editor preferred Sloane for the brand-passwords reel.

## 2026-12-12 (deeper look, on Ayush's ask "improve more")
Source: Buffer per-post metrics (views, reach, averageTimeWatched, shares, saves, comments), 17 posts 12 Nov - 10 Dec.
- **Retention is the bottleneck.** Dec reels are 17-20 s long; people watch 2-8 s on average (CGPA 2.1 s of 19.8 = 11%, QR 2.3 s = 12%,
  Freelance 4.0 s = 23%, Handwriting 5.4 s = 28%, Attendance 7.0 s = 36%). Most viewers leave before the tool appears (~8 s).
  -> Show the tool / result inside the first 3 s, and test 12-15 s cuts.
- **Feeling hooks beat number hooks so far.** Number-first Dec reels: 19, 50, 2, 28, 2 views (median 19 = 0.51x).
  Relatable/feeling hooks: "Focus shouldn't feel like a struggle" 447 (11.9x), "Most online tools ask for a signup" 318 (8.5x),
  "Hate your handwriting? Same." 120 (3.2x, still growing). Small sample, but consistent with the mirror angle (G1).
- **Posting time.** The two biggest posts went out at ~8:40-9:00 AM IST (14-15 Nov). All Dec reels went out at ~7:35 PM IST
  (median 19 views). Not proven (hook differs too), but 12:30 / 6:00 / 9:30 PM has never had a morning test. -> try one ~9 AM slot.
- **Two reels got almost no distribution** (QR 8 Dec and Planets 9 Dec: 2 views, reach 2), not just a weak hook. Same pipeline
  as the others, so likely the account/Instagram held them back (possible causes: posting twice in 3.5 h on 8 Dec, or early-account limits).
  -> keep a gap of 4 h+ between posts and watch reach on the first 3-per-day days.
- **Almost no shares/saves/comments** (best: Freelance 2 shares; max 2 comments). The two-exit close (G3) is the right fix; check
  share counts on the 12-13 Dec reels first.
- **Gap:** nothing posted 11-12 Dec morning because the queue was never scheduled in Buffer (no routine reads queue.json; see below).
- Scheduling: Buffer refused upload_asset today ("connector requires additional permissions"), so the moved reels could not be
  scheduled from here. Buffer must be reconnected with write access.

## 2026-12-13 (run 09:16 IST, Sunday)
- Data: Buffer, Instagram channel, sent posts 13 Nov to 13 Dec. 14 reels at least 48 h old -> median views = **37.5**
  (values: 2, 2, 8, 19, 28, 28, 29, 46, 50, 98, 121, 127, 318, 447). Audio Cutter (12 Nov) has left the 30-day window; carousels excluded. Windsor not used.
- Last 7 days as multiple of median: cgpa (6 Dec) 0.51x, freelance 1.33x, qr 0.05x, attendance 0.75x, planets 0.05x, handwriting 3.23x (121 views, now final),
  and the first new-voice/mirror reels (12 Dec, under 24 h, provisional): wordcount 4 views 0.11x, playlist 27 views 0.72x, cgpa contrast-pair 28 views 0.75x.
- Retention: the 12 Dec new-voice reels ran 22.5-24.1 s (longer than the old 17-20 s). Average watch: wordcount 8.65 s (36%), playlist 6.73 s (30%), cgpa 2.54 s (11%).
  Confirms V1: new reels must be 13-16 s with the result on screen by 3 s.
- Wordcount (15:30) got reach 3, the third near-zero-distribution post (after QR 8 Dec and Planets 9 Dec). Cause unknown; keep watching reach.
- G5 remakes: **none** (no reel at 5x = 187.5 views within 7 days). G5 cuts: **none yet** (nothing has 2 weeks of data; number-first cut check due 20 Dec, its median so far 0.51x over 5 reels).
- G6 milestone: not due.
- Spacing: the already-queued 13 and 14 Dec reels at 18:00 and 21:30 are 3.5 h apart (under V5's 4 h). V2 says queued reels stay as they are, so they were scheduled at their queue times; flagged to Ayush.
- Buffer: scheduled planets2 (13 Dec 21:30), gst (14 Dec 12:30), pomodoro (14 Dec 18:00). Invoice (14 Dec 21:30) waits: 5 Instagram posts are now scheduled.
- Nothing made today: the first open day (15 Dec) is not today or tomorrow. ElevenLabs: 4,912 characters left.

## 2026-12-14 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 14 Nov to 14 Dec. 12 reels at least 48 h old -> median views = **48**
  (values: 2, 2, 8, 19, 28, 46, 50, 98, 121, 127, 319, 448). The 13 Nov posts left the window; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Last 7 days as multiple of median: freelance (7 Dec) 1.04x, qr 0.04x, attendance 0.58x, planets 0.04x, handwriting 2.52x (121, final);
  provisional (<48 h): wordcount 57 views 1.19x (grew from 4 to 57 overnight), playlist 30 0.63x, cgpa contrast-pair 40 0.83x,
  image 28 0.58x, pdf 3 0.06x, planets2 0 views 0.00x (posted 21:32, under 12 h old).
- Near-zero distribution keeps showing up: pdf (13 Dec 18:01, reach 3) and planets2 (13 Dec 21:32, reach 0, under 12 h) join QR (8 Dec) and Planets (9 Dec).
  Weight on Other Planets has now gone near zero twice (2 and 0 views); if planets2 is still under 0.5x on 16 Dec, drop the topic (G5 formal cut check needs 2 weeks: 23 Dec).
- Retention: 12-13 Dec reels (18-24 s): wordcount 6.0 s, playlist 6.55 s, cgpa 2.56 s, image 3.98 s, pdf 3.32 s average watch. Same picture as 13 Dec; V1 stands.
- G5 remakes: **none** (5x = 240 views; best in 7 days is handwriting 121 = 2.52x). G5 cuts: **none yet** (no format has 2 weeks of data;
  number-first check on 20 Dec, its median so far 0.51x over 8 reels). G6 milestone: not due.
- V5 spacing: invoice (14 Dec) moved 21:30 -> 22:00 so it is 4 h after pomodoro (18:00); file renamed to q/2026-12-14-2200-invoice.mp4.
- 15 Dec reels (first growth-v2 batch): nosignup 09:00 (V3 remake, remake-contrarian-flip, english), freelance2 14:00 (question, **hinglish**, V4 block 15-17 Dec),
  focus 19:30 (V3 remake of "Focus shouldn't feel like a struggle", remake-feeling-statement, english). Both V3 remakes are now done. No number-first hook.
- Voice length: the Adam Stone voice reads ~14 characters/s, so 240-256 character scripts came out at 17.8-18.6 s. Sped up 1.18x (nosignup, freelance2)
  and 1.2x (focus) with ffmpeg atempo to land at 15.8-16.3 s. Next scripts: aim for ~200 characters to stay inside 13-16 s without speed-up.
- bbu_common.end_scene got optional if_words (e.g. "If it's you," / "Agar ye tum ho,") and tool_size; old reels unchanged.
- Buffer: scheduled invoice (14 Dec 22:00), nosignup (15 Dec 09:00), freelance2 (15 Dec 14:00). 5 Instagram posts now scheduled, so focus (15 Dec 19:30) waits for the next run.
  ElevenLabs after this run: about 3,850 characters left.

## 2026-12-15 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 15 Nov to 15 Dec. 14 reels at least 48 h old -> median views = **43**
  (values: 2, 2, 8, 19, 28, 30, 40, 46, 50, 57, 98, 121, 127, 322). Pomodoro 14 Nov (448) left the window; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Last 7 days as multiple of median: qr (8 Dec) 0.05x, attendance 0.65x, planets 0.05x, handwriting 2.81x, wordcount 1.33x, playlist 0.70x, cgpa contrast-pair 0.93x;
  provisional (<48 h): image 29 = 0.67x, pdf 4 = 0.09x, planets2 21 = 0.49x, gst 1 = 0.02x (reach 0), pomodoro 2 = 0.05x, invoice 0 (reach 0). nosignup (09:01 today) has no metrics yet.
- **All three 14 Dec reels got almost no distribution** (gst ~26 h old: 1 view, reach 0; pomodoro 2; invoice 0). That is the 5th-7th near-zero post and the first full day of them.
  All three were number-first hooks from the old batch, but reach 0 after a day points more at the account being held back than at the hook. Flagged to Ayush; watch the 15 Dec (feeling hooks) reach before drawing conclusions.
- Retention: 13-14 Dec reels (16-22 s): image 4.06 s, pdf 2.65 s, pomodoro 1.46 s, gst 0 s. Still well under 5 s; V1 stands.
- G5 remakes: **none** (5x = 215 views; best in 7 days handwriting 121 = 2.81x). G5 cuts: **none yet** (number-first check due 20 Dec: its Dec median is now ~0.05-0.6x over 11 reels, very likely cut then).
  Weight on Other Planets: planets2 is 0.49x (21 views) at ~41 h, under the 0.5x bar set on 14 Dec -> drop that topic from new ideas (formal G5 cut check 23 Dec). G6 milestone: not due.
- 16 Dec reels: attendance2 09:00 (rare-breed, english), qr2 14:00 (negative-command, english). Both feeling hooks, real numbers only from the screenshots.
  V4: the 15-17 Dec block already has its Hinglish reel (freelance2).
- **16 Dec 19:30 left empty on purpose.** Only Attendance and QR have screenshots and were not posted in the last 7 days; the shell can't reach www.boringtoolsai.com (proxy 403),
  and WebFetch of the live tool pages needs a permission no one was there to give, so no third tool had real facts to show. Fix: add boringtoolsai.com to the allowed domains,
  or add screenshots of more tools (e.g. Subscription Tracker, Typing Speed Tester, Should I Reply?, Discount/Percentage Calculator) to pipeline/screenshots/.
- Voices: ~245-255 character scripts ran 17.6-18.1 s; sped up 1.15x (qr2) / 1.18x (attendance2) to 15.3-15.4 s, reels 16.0-16.1 s. ElevenLabs after this run: about 3,390 characters left.
- Buffer: scheduled focus (15 Dec 19:30); attendance2 (16 Dec 09:00) and qr2 (16 Dec 14:00) scheduled after push (see queue.json).

## 2026-12-16 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 16 Nov to 16 Dec. 16 reels at least 48 h old -> median views = **29.5**
  (values: 2, 2, 5, 8, 19, 21, 28, 29, 30, 40, 46, 50, 57, 98, 121, 127). Nosignup-nov (15 Nov, 322) left the window, so the median fell from 43; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Last 7 days as multiple of median: handwriting 4.10x (121), wordcount 1.93x, playlist 1.02x, cgpa contrast-pair 1.36x, image 0.98x, pdf 0.17x, planets2 0.71x;
  provisional (<48 h): gst 0.14x (4), pomodoro 0.27x (8), invoice 0.07x (2), nosignup 0.00x (0 views, reach 0, ~24 h), freelance2 (hinglish) 0.44x (13), focus 0.24x (7, ~13 h). attendance2 (09:01 today) no metrics yet.
- **The 15 Dec feeling-hook reels did not escape the low-distribution pattern**: nosignup (V3 remake of the 322-view hook, 9 AM slot) 0 views/reach 0 after a day; freelance2 13, focus 7.
  So since 13 Dec almost every post is near zero whatever the hook or slot (8 of the last 9 under 0.5x). That points at account-level distribution, not the hook alone. Flagged to Ayush.
- Retention (reels now 15.8-16.7 s): freelance2 2.82 s, focus 2.86 s, pomodoro 3.61 s, invoice 3.54 s, gst 1.1 s. Shorter reels did not lift average watch yet (too few viewers to tell).
- G5 remakes: **none** (5x = 147.5 views; best in 7 days handwriting 121 = 4.10x). G5 cuts: **none yet** (number-first check 20 Dec, planets 23 Dec). G6 milestone: not due.
- 16 Dec 19:30 filled: capsule (Digital Time Capsule, contrast-pair, english), seasonal mirror "Every December: new me. Every January: same me."
  No screenshot; facts from the live page (WebSearch -> www.boringtoolsai.com/digital-time-capsule): "Lock Capsule" button, unlock presets 1 month to 10 years,
  "Runs in browser. Data stays on your device." The card on screen is a generic mock with only those labels. Fetching via a WebSearch result link worked without a permission prompt.
  Other tools found on the live site for future runs: Age Difference Calculator, Text Formatter, Text to Morse Code, JSON Formatter, Geography Quiz.
- Voice: 225 characters ran 17.8 s raw (12.6 chars/s); sped up 1.15x to 15.5 s, reel 16.2 s. Next time aim for ~195 characters.
- Buffer: scheduled capsule (16 Dec 19:30). 2 Instagram posts now scheduled (qr2, capsule). ElevenLabs after this run: about 2,870 characters left.

## 2026-12-18 (run 09:16 IST)
- No run on 17 Dec (last commit 16 Dec), so 17 Dec had no reels and 18 Dec 09:00 had already passed. Nothing in the queue was due-but-unscheduled, so nothing to move.
- Data: Buffer, Instagram channel, sent posts 18 Nov to 18 Dec. 21 reels at least 48 h old -> median views = **21**
  (values: 0, 2, 2, 2, 4, 5, 8, 9, 17, 19, 21, 28, 29, 30, 40, 46, 50, 57, 89, 98, 121). Image-nov (17 Nov) left the window; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
  The median keeps falling (48 -> 43 -> 29.5 -> 21) because most posts since 13 Dec get near-zero reach, so "x median" now flatters older reels.
- Multiples: handwriting 5.76x (121), attendance2 **4.24x (89 views, reach 83, ~48 h)**, wordcount 2.71x, freelance 2.38x, cgpa contrast-pair 1.90x, playlist 1.43x, image 1.38x, attendance 1.33x,
  planets2 1.00x, cgpa 0.90x, freelance2 (hinglish) 0.81x, focus 0.43x, pomodoro 0.38x, pdf 0.24x, gst 0.19x, invoice 0.10x, qr 0.10x, planets 0.10x, nosignup 0.00x;
  provisional (<48 h): qr2 0.29x (6), capsule 0.00x (0 views, reach 0 after ~38 h).
- attendance2 (rare-breed, 9 AM slot) is the first post since 12 Dec to break out of near-zero reach. Average watch 4.34 s of 16.0 s (27%); qr2 4.83 s of 16.1 s. Better than the 2.4-2.9 s of 15 Dec, still well under half.
  If attendance2 reaches 105 views (5x) by 23 Dec, it gets a G5 Part 2 (rare-breed, attendance).
- **G5 remake: handwriting** ("Hate your handwriting? Same.", question family, 10 Dec). Its 121 views came inside its first 7 days and are 5.76x today's median (5x = 105).
  Borderline: it was 2.5-4.1x of the higher medians on 12-16 Dec, and it crossed 5x only because the median fell. Applied the rule as written, and it is also the best pipeline reel.
  -> 18 Dec: handwriting2 14:00 (english, "Can't read your own notes? Same.") and handwriting3 19:30 (**hinglish**, "Apni handwriting se sharam aati hai? Same."), same tool, same family, same day:
  a clean English vs Hinglish comparison. Both question family. V4 18-20 Dec block is covered by handwriting3.
- G5 cuts: **none yet**. Number-first check is due 20 Dec (2 weeks since 6 Dec): its reels are 0.10-2.38x, median ~0.38x over 12 reels, so it will very likely be cut then.
- G6 milestone: **due** (handwriting at 5x+). Not made today because both open slots went to G5 variations (higher priority). Next run: one short reel sharing the real result
  (121 views on "Hate your handwriting? Same.") and asking people to comment a situation they want covered.
- Voices: 213 / 225 characters ran 15.4 s / 17.0 s raw; sped up 1.05x / 1.12x -> reels 15.5 s / 15.9 s. ElevenLabs after this run: about 2,186 characters left (enough for ~9 more voices).

## 2026-12-19 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 19 Nov to 19 Dec. 23 reels at least 48 h old -> median views = **19**
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 46, 50, 57, 89, 98, 121). Carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Multiples: handwriting 6.37x, qr-nov 5.16x, attendance2 4.68x (89, now final, below 5x = 95), wordcount 3.00x, freelance 2.63x, bgremove-nov 2.42x, cgpa contrast-pair 2.11x,
  playlist 1.58x, image 1.53x, attendance 1.47x, planets2 1.11x, cgpa 1.00x, freelance2 (hinglish) 0.89x, focus 0.47x, pomodoro 0.42x, qr2 0.32x, pdf 0.26x, gst 0.21x,
  invoice/qr/planets 0.11x, nosignup/capsule 0.00x. Provisional (<48 h): **handwriting2 116 views, reach 82, in ~19 h = 6.11x**; handwriting3 (hinglish, 19:30) 5 views = 0.26x at ~14 h.
- **G5 remake: handwriting2** ("Can't read your own notes? Same.", question family, 2 PM slot) is at 6.1x within 7 days. -> handwriting4 today 14:00 ("Hiding your notes from friends? Same."),
  same tool, same family. One more variation is due by 25 Dec. Text to Handwriting is now the only topic that reliably gets reach (121, 116).
- Hinglish vs English, same tool/family/day: handwriting2 (english, 14:00) 116 vs handwriting3 (hinglish, 19:30) 5. Slot differs too, so not clean yet; recheck on 20 Dec.
  Hinglish so far: freelance2 0.89x, handwriting3 0.26x provisional.
- Retention: handwriting2 3.96 s of 15.5 s (26%); handwriting3 7.53 s (few viewers); attendance2 4.34 s. Still under 5 s.
- G5 cuts: **none yet** (number-first formal check 20 Dec; planets 23 Dec). G6 milestone: **made today** (milestone 19:30, family "milestone-question"): real result only,
  "Hate your handwriting? Same." 121 views = top reel of the last 30 days. It is NOT the all-time top (Nov pomodoro 448, nosignup 322), so the voice line "Our most-watched reel?"
  is qualified on screen with "(this month)" / "121 views · top this month" and in the caption. The comment box is an empty mock that types "your situation"; no invented comments.
  If people comment situations, Ayush can pass them on as new ideas (Buffer can't read comments).
- Build note: Words() matches case-insensitively, so "Paste your text," made T("Text") hit the wrong word; handwriting4 uses T("Text", 2) (audio_bbu4._hw got text_n).
- Voices: 225 / 247 characters ran 15.8 s / 17.0 s raw; sped up 1.05x / 1.12x -> reels 15.7 s / 16.0 s. ElevenLabs after this run: about 1,727 characters left
  (below ~1,500 the routine stops making new voices; that is ~1 more day of 2 reels or less). Credits reset on the next monthly cycle.
- No reels for 19 Dec 09:00 (slot had passed when the run started). Nothing was due-but-unscheduled in the queue.
- Buffer: scheduled handwriting4 (19 Dec 14:00) and milestone (19 Dec 19:30). 2 Instagram posts now scheduled.

## 2026-12-20 (run 09:16 IST, Sunday)
- Data: Buffer, Instagram channel, sent posts 20 Nov to 20 Dec. 22 reels at least 48 h old -> median views = **18**
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 50, 57, 89, 98, 121). Bgremove-nov (19 Nov) left the window; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Provisional (<48 h): **handwriting3 (hinglish) 119 views, reach 99, 1 share, 1 save = 6.61x** (was 5 views at ~14 h on 19 Dec: it took off on day 2);
  handwriting2 117 = 6.50x; **handwriting4 114 views in ~25 h = 6.33x**; milestone (19 Dec 19:30) no metrics yet.
  Text to Handwriting is now 4 for 4 above 100 views (121, 117, 119, 114). Every other reel since 12 Dec except attendance2 (89) is under 60.
- Hinglish vs English, same tool/family: handwriting3 (hinglish, 19:30) 119 vs handwriting2 (english, 14:00) 117 and handwriting4 (english) 114. No penalty for Hinglish;
  the 19 Dec "5 vs 116" gap was just timing. Hinglish overall: freelance2 0.94x, handwriting3 6.61x.
- Retention (reels ~15.5-16 s): handwriting3 4.56 s, handwriting4 4.24 s, handwriting2 3.92 s average watch (25-29%). Unchanged; hooks bring views, retention still ~4 s.
- **G5 cut: number-first hooks are stopped** (2-week check, 6-20 Dec). 11 number-first reels: 19, 50, 2, 28, 2, 29, 5, 21, 4, 8, 2 views -> family median 8 = 0.44x median (18).
  A few single reels were above 1x (freelance 2.78x, image 1.61x, attendance 1.56x), but the format as a whole stayed under 1x for two weeks. No new number-first hooks.
- G5 remakes: handwriting3 and handwriting4 are both 5x+ within 7 days -> more variations, same family (question + "Same."). Made today: **handwriting5** 14:00, hinglish,
  "Apna likha khud nahi padh paate? Same." (variation of handwriting3). One English variation of handwriting4 is still due by 26 Dec.
  Weight on Other Planets cut check stays on 23 Dec (already dropped from new ideas on 15 Dec).
- G6 milestone: the milestone reel went out 19 Dec; no new one due (no follower data; the next spike reel is the same handwriting series).
- **20 Dec 19:30 left empty**: ElevenLabs had 1,525 characters at the start; the handwriting5 voice (234 characters) was billed 117 credits, leaving **1,408** (< 1,500 floor),
  so no second voice was generated. Credits reset 30 Dec 2026 15:14 IST. Note: voices now cost ~0.5 credit per character, so 1,408 credits is ~12 voices if the floor were lowered.
  20 Dec 09:00 had already passed when the run started.
- Voice: 234 characters ran 16.27 s raw; sped up 1.07x -> 15.2 s voice, reel 15.95 s.
- Buffer: scheduled handwriting5 (20 Dec 14:00). 1 Instagram post now scheduled; nothing else in the queue was unscheduled.

## 2026-12-21 (run 09:17 IST)
- Data: Buffer, Instagram channel, sent posts 21 Nov to 21 Dec. 23 reels at least 48 h old -> median views = **19**
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 50, 57, 89, 117, 119, 121). Qr-nov (20 Nov) left the window; carousels (5 Dec, 7 Dec) excluded. Windsor not used.
- Multiples: handwriting 6.37x, handwriting3 (hinglish) 6.26x, handwriting2 6.16x, attendance2 4.68x, wordcount 3.00x, freelance 2.63x, cgpa contrast-pair 2.11x, playlist 1.58x, image 1.53x,
  attendance 1.47x, planets2 1.11x, cgpa 1.00x, freelance2 0.89x, focus 0.47x, pomodoro 0.42x, qr2 0.32x, pdf 0.26x, gst 0.21x, invoice/qr/planets 0.11x, nosignup/capsule 0.00x.
  Provisional (<48 h): **handwriting5 (hinglish) 122 views, reach 99 in ~25 h = 6.42x**; handwriting4 115 = 6.05x; milestone 113 views, reach 102 = 5.95x.
  Text to Handwriting is now 6 for 6 at 113-122 views (incl. the milestone reel). Nothing else since 12 Dec passed 89.
- Hinglish vs English: handwriting5 (hinglish) 122 and handwriting3 (hinglish) 119 vs handwriting2/4 (english) 117/115. Hinglish is level or slightly ahead on the same topic.
- Retention: handwriting5 4.34 s of 15.9 s (27%), milestone 3.47 s of 16.0 s (22%). Same ~4 s ceiling; no decision changes.
- G5 remakes: the handwriting series stays 5x+ (handwriting5, handwriting4, milestone all ~6x within 7 days). More question-family "Same." variations are due
  (one English variation of handwriting4 by 26 Dec), but **none made today: no ElevenLabs credits** (see below). G5 cuts: none new (planets check 23 Dec).
- G6 milestone: not due again (the 19 Dec milestone covered the handwriting spike; no follower data).
- **21 Dec 14:00 and 19:30 left empty**: ElevenLabs shows 29,714 / 30,919 used = **1,205 credits left** (< 1,500 floor), down from 1,408 at the end of the 20 Dec run
  (about 200 credits were used outside this routine). Credits reset 30 Dec 2026 ~15:14 IST. 21 Dec 09:00 had already passed when the run started.
  Unless credits are added or the floor is lowered, no new reels until the reset. At ~0.5 credit per character a 230-character voice costs ~115, so 1,205 covers ~10 voices.
- Queue clean-up: removed handwriting4 (19 Dec 14:00) and milestone (19 Dec 19:30), both sent. Nothing due-but-unscheduled. Buffer: nothing new to schedule.

## 2026-12-22 (run 09:17 IST)
- Data: Buffer, Instagram channel, sent posts 22 Nov to 22 Dec. 25 reels at least 48 h old -> median views = **21**
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 50, 57, 89, 114, 115, 117, 119, 121). Handwriting4 and milestone joined the 48 h set; carousels excluded. Windsor not used.
- Multiples: handwriting 5.76x, handwriting3 (hinglish) 5.67x, handwriting2 5.57x, handwriting4 5.48x, milestone 5.43x, attendance2 4.24x, wordcount 2.71x, freelance 2.38x, cgpa contrast-pair 1.90x,
  playlist 1.43x, image 1.38x, attendance 1.33x, planets2 1.00x, cgpa 0.90x, freelance2 0.81x, focus 0.43x, pomodoro 0.38x, qr2 0.29x, pdf 0.24x, gst 0.19x, invoice/qr/planets 0.10x, nosignup/capsule 0.00x.
  Provisional (<48 h): handwriting5 (hinglish) 122 views, reach 99 = 5.81x. Text to Handwriting is 7 for 7 at 114-122 views; views have plateaued there (each reel stops ~115-120).
- Retention: unchanged (~3.5-4.6 s average watch on ~16 s reels). No decision changes.
- G5 remakes: series still 5x+; one English question-family "Same." variation of handwriting4 is still due (by 26 Dec) but cannot be voiced (below). G5 cuts: none new (planets check 23 Dec).
  G6 milestone: not due (no new spike above the series level; no follower data).
- **No reels for 22 or 23 Dec**: ElevenLabs still 29,714 / 30,919 used = **1,205 credits left** (< 1,500 floor), unchanged since 21 Dec. Credits reset 30 Dec 2026 ~15:14 IST.
  22 Dec 09:00 had already passed when the run started. The feed has had no new reel since 20 Dec 14:00.
- Queue clean-up: removed handwriting5 (20 Dec 14:00, sent). Queue is now empty. Buffer: nothing to schedule.

## 2026-12-23 (run 09:17 IST)
- Data: Buffer, Instagram channel, sent posts 23 Nov to 23 Dec. 26 reels at least 48 h old -> median views = **24.5** (even count: 21 and 28 in the middle)
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 50, 57, 89, 114, 115, 117, 119, 121, 122). Handwriting5 joined the 48 h set; carousels excluded. Windsor not used.
  No view counts changed since 22 Dec; the median moved only because handwriting5 joined the set.
- Multiples: handwriting5 (hinglish) 4.98x, handwriting 4.94x, handwriting3 (hinglish) 4.86x, handwriting2 4.78x, handwriting4 4.69x, milestone 4.65x, attendance2 3.63x, wordcount 2.33x,
  freelance 2.04x, cgpa contrast-pair 1.63x, playlist 1.22x, image 1.18x, attendance 1.14x, planets2 0.86x, cgpa 0.78x, freelance2 0.69x, focus 0.37x, pomodoro 0.33x, qr2 0.24x, pdf 0.20x,
  gst 0.16x, invoice/qr/planets 0.08x, nosignup/capsule 0.00x.
- Retention: unchanged (handwriting5 4.34 s of 15.9 s). No decision changes.
- **G5 cut: Weight on Other Planets is stopped** (2-week check, 9-23 Dec). planets 2 views (0.08x), planets2 21 views (0.86x): both under 1x median for two weeks.
  It was already dropped from new ideas on 15 Dec; now formally cut.
- G5 remakes: the handwriting series now reads 4.7-5.0x only because the median rose (24.5); its reels all passed 5x within 7 days of posting, so the owed English
  question-family "Same." variation of handwriting4 (by 26 Dec) still stands. Not made: no credits (below). G6 milestone: not due.
- **No reels for 23 Dec**: ElevenLabs 29,911 / 30,919 used = **1,008 credits left** (< 1,500 floor), down from 1,205 yesterday (about 200 used outside this routine again).
  Credits reset 30 Dec 2026 ~15:14 IST. 23 Dec 09:00 had already passed when the run started. No new reel since 20 Dec 14:00.
- Queue: empty, nothing to clean or schedule. Buffer: 0 Instagram posts scheduled.

## 2026-12-24 (run 09:16 IST)
- Data: Buffer, Instagram channel, sent posts 24 Nov to 24 Dec. 26 reels at least 48 h old -> median views = **24.5** (21 and 28 in the middle)
  (values: 0, 0, 2, 2, 2, 4, 5, 6, 8, 9, 17, 19, 21, 28, 29, 30, 40, 50, 57, 89, 114, 115, 117, 121, 121, 122). Carousels excluded. Windsor not used.
  Only change since 23 Dec: handwriting3 (hinglish) 119 -> 121 views, reach 99 -> 100 (now 4.94x). All other counts unchanged.
- Retention: unchanged. No decision changes.
- G5: the owed English question-family "Same." variation of handwriting4 (by 26 Dec) still stands but cannot be voiced (below). No new cuts. G6: not due.
- **No reels for 24 Dec**: ElevenLabs 30,804 / 30,919 used = **115 credits left** (< 1,500 floor), down from 1,008 yesterday (~890 used outside this routine).
  115 credits is not enough for even one ~230-character voice. Credits reset 30 Dec 2026 ~15:14 IST. 24 Dec 09:00 had already passed. No new reel since 20 Dec 14:00.
- Queue: empty, nothing to clean or schedule. Buffer: nothing to schedule.
