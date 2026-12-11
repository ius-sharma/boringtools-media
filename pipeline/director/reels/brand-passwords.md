# brand-passwords (experiment #1)

## Brief
- Product: BoringTools (boringtoolsai.com), small everyday tools, free, no account
- For: Indian college student / new freelancer who needs ONE small task done now and hits a signup wall
- Pain: "I just needed to merge one PDF… and it wants me to make an account."
- Aha: the tool opens and works straight away, no login; files stay in the browser
- Proof: real PDF Merger screenshot ("export 100% in your browser"); GST ₹1,180, Invoice $1,410.00, Attendance "44 can miss", Image Compressor
- Takeaway: "Don't sign up for small tasks. BoringTools just does it."
- Action: boringtoolsai.com, free, no signup. Length: 40 s, voice wall to wall.

## Hook (approved)
Family: real stat + number + visual villain. "The average person has a hundred and twenty passwords." (NordPass study, 2026: 120 per user, 1,509 NordPass users)

## Script (approved, 118 words, 701 chars)
[excited] The average person has a hundred and twenty passwords. A hundred and twenty! Be honest. How many are for a website you used once? Welcome to Boring But Useful. You just want to merge two PDFs for an assignment. Then it's sign up. Verify your email. Enter the OTP. Boom, password one twenty-one. Next time, skip all that. Open BoringTools, pick PDF Merger, drop in your files. Reorder the pages, rotate the wrong one, delete the extra, export. Done. Best part? Your files never leave your browser. Nothing gets uploaded. Same for GST, invoices, attendance and photos. No account. BoringTools. Free, no signup. Send this to someone with a hundred and twenty passwords. If this is you, welcome.

## Beat sheet (times estimated; lock to word timestamps after the voice)
| # | Start | End | Voice | On screen | Visual / motion | UI shot | SFX |
|---|---|---|---|---|---|---|---|
| 1 | 0.0 | 1.6 | "The average person has" | **0** → rolling (orange, 230 px, y 760) | Counter starts at 0 on frame 0; generic "Sign up" popups start popping in behind (blurred, 40%) | – | tick roll, soft pop per popup |
| 2 | 1.6 | 3.0 | "a hundred and twenty passwords." | **120** lands; "passwords" (80 px); tag "NordPass study, 2026" (40 px grey, y 1480) | Counter lands with 8% overshoot; popup wall keeps filling | – | hit on land |
| 3 | 3.0 | 4.2 | "A hundred and twenty!" | 120 | Fast push-in 1.15× on 120, popups fill the screen, 2-frame shake | – | boom/whoosh |
| 4 | 4.2 | 5.0 | "Be honest." | "Be honest." (80 px) | Popups dim to 25%, 120 shrinks to top | – | soft click |
| 5 | 5.0 | 7.0 | "How many are for a website you used once?" | word by word; **ONCE?** orange 150 px | ONCE pops with back-out | – | pop |
| 6 | 7.0 | 8.2 | "Welcome to Boring But Useful." | Series ident (dashed selection box) | `kit/series_card.py` unchanged | – | whoosh + soft chime |
| 7 | 8.2 | 10.0 | "You just want to merge two PDFs for an assignment." | two PDF icons + "merge" arrow | Icons slide in from left/right, meet in centre | – | swish |
| 8 | 10.0 | 11.0 | "Then it's sign up." | Generic popup "Create account" | Drops onto the PDFs, bounce | – | thud |
| 9 | 11.0 | 12.0 | "Verify your email." | Popup "Check your inbox" | Drops, offset +40 px | – | thud |
| 10 | 12.0 | 13.2 | "Enter the OTP." | Popup with 6 OTP boxes | Boxes fill ●●●●●● one by one | – | thud + 6 ticks |
| 11 | 13.2 | 15.2 | "Boom, password one twenty-one." | Counter **120 → 121** | Counter drops back in at top, flips to 121, popups shake | – | ding |
| 12 | 15.2 | 16.8 | "Next time, skip all that." | – | Popups shatter and fly out with blur; colour flip dark → light | – | riser → whoosh |
| 13 | 16.8 | 18.4 | "Open BoringTools," | PDF Merger card | Real screenshot card rises, eased | 38-329Z crop (16,110,524,310), header with Sign in/Register cropped OUT | whoosh |
| 14 | 18.4 | 19.6 | "pick PDF Merger," | badge "PDF Merger & Page Manager" | Push-in 1.4× on the badge, rest dimmed to 35% | same crop | click |
| 15 | 19.6 | 21.0 | "drop in your files." | Drop zone | Two PDF icons fall into the drop zone, ripple on "Choose PDF Files" | 38-329Z crop (36,335,504,605) | drop + click |
| 16 | 21.0 | 24.6 | "Reorder the pages, rotate the wrong one, delete the extra, export." | 4 action pills Reorder / Rotate / Delete / Export | Pills pop in on each verb; real page-manager screenshot behind (NEEDED) | **needs a real screenshot of the page manager after upload**; fallback: subtitle crop (36,235,504,300) with each verb spotlighted | pop ×4 |
| 17 | 24.6 | 25.4 | "Done." | ✓ **Done.** | Check draws on, hit | – | hit |
| 18 | 25.4 | 26.4 | "Best part?" | "Best part?" (90 px) | Quick blur-in | – | whoosh |
| 19 | 26.4 | 28.4 | "Your files never leave your browser." | "export 100% in your browser" highlighted | Spotlight on that line of the real subtitle, lock icon | 38-329Z crop (36,235,504,300) | click |
| 20 | 28.4 | 29.6 | "Nothing gets uploaded." | **0 uploads** | Big 0, upload arrow crossed out | – | thud |
| 21 | 29.6 | 32.6 | "Same for GST, invoices, attendance and photos." | 4 pills with real mini-shots | Each pill pops on its word with a 0.6 s flash of the real result (₹1,180 / $1,410.00 / 44 can miss / compressor) | 40-25-434Z, 40-13-479Z, 38-20-861Z, 40-33-966Z | pop ×4 |
| 22 | 32.6 | 33.6 | "No account." | "No account." + popup with ✕ | ✕ stamps the popup | – | stamp |
| 23 | 33.6 | 35.0 | "BoringTools. Free, no signup." | wordmark, "free · no signup" | `light_scene` on "free"/"signup" | – | hit |
| 24 | 35.0 | 40.0 | "Send this to someone with a hundred and twenty passwords. If this is you, welcome." | End card: BoringTools, "free · no signup", boringtoolsai.com; small "120" callback; "welcome" orange | `end_card`, held ≤1 s after last word | – | music swell |

All popups are plain and unbranded. Safe zone x 60-940, y 220-1570.
