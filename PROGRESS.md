# Intent: progress log

## Current phase

**Phase 2: Visual design and content.** Option B chosen; the medium motion pieces are built in neutral styling. Waiting for your palettes and photos before visual styling starts.

### Phase 2 so far
- Motion level: **medium** (your choice).
- New Framer components (Assets): **Prompt studio card** (5 variants: Speak, Clarify, Enrich, Shield, Deliver), **Try a line (demo)** (7 variants: idle, then ready and result for the sales email, refund with PAN, and injection attempt), and **Masking demo** (Raw, Masked).
- Option B (`/home-option-b`):
  - The hero mock-up panel is replaced by the interactive "Try a line" panel. Pick a sample request, press Generate, and the sample result appears. It's labelled "Demo mode, sample data".
  - The 5-step timeline is replaced by the **Prompt studio**: five tall step blocks on the left and a sticky card on the right that slides into view. As you scroll, the card's message bar fills in, step by step, through the worked example. On tablet and phone the card sits above the steps and sticks under the nav.
  - Security section: the masking demo swaps fake values for tags when it scrolls into view, next to the three security cards.
  - Sticky navigation bar, and sections fade in as they come into view.
- Checked in Framer's desktop preview at 1200px: the demo panel's sample buttons and Generate work, the studio card steps through all five stages while scrolling, and the masking swap runs. Tablet and phone were checked only as static screenshots, not by scrolling in the preview.
- Score is still shown as "__ / 100"; no measured numbers.
- **Palette received (sunset):** #2C1F28 plum, #5D4648 mauve, #BD875E caramel, #F4CF9B sand, #B7C1D3 mist. Rule from you: two warm + one light, or two light + one warm.
- Colour roles: the wireframe greys became `Intent/*` colour styles (Background, Surface, Line, Ink, Muted, Primary, On primary, Accent, On accent). Option B and the three components now use these roles instead of fixed colours.
- Two directions, rendered as full-page screenshots on the Framer design page "Visual directions":
  - **A · Dusk** (two warm + one light): cream background #FBF3E6, sand surfaces, mauve buttons with sand text, caramel accents.
  - **B · Mist** (two light + one warm): near-white background #F7F8FB, mist surfaces, sand accents, caramel buttons with plum text.
- Contrast checked for every text/background pair used: lowest is 4.76 (mauve on mist), and all pass WCAG AA. White on caramel (3.09) fails, so it isn't used.
- The live Option B page is currently set to **Mist**. *(Superseded by your feedback below.)*

### Restyle after your feedback (2026-11-30)
- **Your feedback:** the Dusk and Mist versions looked like "AI slop". You sent a second, warmer palette (brick, orange-red, maroon, wine, dusty mauve, salmon, plum, sand, rose, orange). You asked to keep it light, with a creative background.
- **New "Ember" system** (colour roles updated, contrast checked):

  | Role | Colour | Hex |
  |---|---|---|
  | Background | paper | #FBF5EE |
  | Surface | sand tint | #F6E6D6 |
  | Line | | #EBD7C6 |
  | Text | plum | #342230 |
  | Secondary text | mauve | #734D5E |
  | Buttons | brick, with paper text | #8A4039 (6.75:1) |
  | Highlights | orange, with plum text | #F18B35 (5.99:1) |
  | Masked tags | rose | #B97F91 (4.59:1) |
  | Chips | sand | #F1CB9A |
  | Security band | wine | #4B272F |

- **Typography:** headings in Instrument Serif, with an italic brick line in the hero ("Say it roughly. *Send it safely.*"). Body text stays in Inter. Section labels are no longer uppercase.
- **Creative background:** the hero has a slow animated liquid gradient (Framer shader) in sand, orange, salmon and rose, with grain, fading into the paper colour. The studio card and the early-access card use the same warm gradient.
- **Placeholders replaced:**
  - The three pillar "[Visual]" boxes are now designed scenes: a voice waveform with a Hinglish→English bubble, a price-sheet card showing "Added to prompt", and masked-value rows.
  - The empty icon squares are now Phosphor icons.
  - The wireframe banner is removed. The demo keeps its "Demo mode, sample data" badge.
- **Shapes:** pill-shaped buttons, a frosted sticky navigation bar, and 20px corner radius on cards.
- Checked with screenshots at 1200, 810 and 390px widths, and in the desktop preview.

### Alpine palette (2026-11-30, replaces Ember)
- **Your feedback:** you didn't like Ember. You sent a mountain-autumn photo palette: forest green, slate, ochre, amber and ice blue. I estimated the hex values from the image.
- **Colour roles:**

  | Role | Colour | Hex |
  |---|---|---|
  | Background | mist white | #F6F8F7 |
  | Surface | ice tint | #E6EFF3 |
  | Line | | #D5E1E7 |
  | Text, buttons and security band | forest | #0B3D2E |
  | Secondary text | slate | #4A5568 |
  | Highlights | amber | #F4A623 |
  | Chips | amber tint | #FBE7BF |
  | Masked tags | ice | #A8C5D6 |
  | Hero italic line and icons | ochre | #B97C10 |

- **Contrast:** forest on mist is 11.4:1 and slate on mist is 7.1:1. Ochre is 3.3:1, so it's only used for large text and icons.
- **Gradients:** the hero background, studio card and early-access card now use a mist, ice, pale amber and amber gradient. The fonts and layout are unchanged from the Ember restyle.
- **Your feedback:** no ray effect in the hero. I removed the animated gradient, and the hero is now plain mist white. You offered pictures for the hero, so the hero image is waiting on your photos. The studio card and early-access card gradients stay.
- **Your feedback:** use the early-access card's gradient for the hero, and add the logo.
  - The hero is now a still amber→sand→ice gradient (#EDAE45 → #D9BC88 → #ADC6D4), with no animation.
  - All hero text is forest green so it stays readable on amber (about 6:1 or better). The italic line moved from ochre to forest green, because ochre is too faint on amber. The "How it works" button now has a light fill.
- **Logo:** your file is saved as `brand/intent-logo-original.webp`. I made a transparent version (`brand/intent-logo.png`) and a mark-only version (`brand/intent-mark.png`). The transparent logo is uploaded to Framer and sits in the nav at 131×30, linked to "/" with alt text "Intent". The footer still uses a text wordmark.
- **Flowing string (your request, like Wispr Flow):** a thin curved line behind the hero, with rough English and Hinglish requests drifting along it. It starts low on the left and sweeps up behind the Try a line panel.
  - Framer strips plain SVG animation, so it's a small code component, `FlowingString.tsx` (React + framer only, no new dependencies), filed under Assets → "Intent code components".
  - Text, speed, colour, text opacity, line opacity and font size are all editable in Framer.
  - It stops for visitors who have reduced motion turned on, and it's hidden from screen readers.
  - Shown on desktop and tablet; hidden on phone to keep the small screen clean.
  - Confirmed moving in the desktop preview.

### Phone fixes (your feedback: overlapping and missing parts on phone, no string)
- **String on phone:** a "Phone band" shape was added to FlowingString. A second instance sits between the hero text and the Try a line panel, visible on phone only. Confirmed moving in the phone preview.
- **Prompt studio on phone and tablet:**
  - The sticky card was the cause of the overlap: step text showed through while the card faded in, it ran a step behind, and it covered the last step.
  - Phone and tablet now show a static card under each step, pinned to that step's stage. The sticky card is desktop-only.
  - Card heights are fitted per step, and the header labels are shortened ("1/5 · Speak" and so on).
  - The progress chips now wrap instead of running off the edge.
  - The prompt text in the card is Geist Mono 12–13px so it fits.
- **Deliver stage (all sizes):** shows the input, the masked chip, the final prompt and "Score __/100". The Asked/Added chips are dropped there because the prompt already includes them.
- **Early access on phone:** the email field and button are now stacked and centred.
- **Footer on phone:** the tagline sits on its own line, with the links on one wrapping row below.
- **Masking demo:** shows the tags correctly in the live phone preview. The empty bars in an earlier static screenshot were captured mid-animation.
- Scrolled through the whole page in the 390px phone preview to check it.

### Walkthrough video (2026-11-30)
- `media/intent-walkthrough.mp4`: 60 seconds, 1512×972, H.264, recorded from the Framer desktop preview with ffmpeg screen capture.
  - Covers the flowing hero string, the Try a line demo (sales email → refund with PAN → blocked injection), the Prompt studio scroll, the problem strip, the three pillars, the extras, the security band with the masking demo, and early access.
  - Ends with an 8-second outro: logo, "Speak, Shape, Secure." and a one-line description.
- To keep the demo panel from moving when results appear, the hero is now top-aligned instead of vertically centred.
- The phone view isn't in the video: the scripted phone switch didn't land at the top of the page, so I cut it.

### Local copy on localhost (2026-12-01)
- With your approval, the site is published to a hidden Framer test link: https://nice-feature-000490.framer.app (version 4e358c0dc).
  - Every page is marked no-index, and the server sends `X-Robots-Tag: noindex`, so search engines won't list it. It's still reachable by anyone with the link.
  - It shows Framer's free-plan "Made in Framer" badge.
  - The site title and description are set on the project.
- `tools/mirror_site.py` downloads `/home-option-b` with its scripts, fonts and images into `site-local/`, which git ignores.
- `tools/serve_local.py` serves it at http://localhost:8080. The root URL redirects to `/home-option-b`. Files the page asks for later are fetched from Framer once and cached, so the copy works offline after the first full visit.
- Checked in the browser: the page renders, all files load from localhost, the Try a line demo works (Sales email → Generate), and the studio cards, pillars and masking tags show. The site-search index can't be downloaded (403), which this page doesn't use.
- The local copy is a snapshot: re-publish in Framer and re-run the downloader to pick up changes.

### Deployed-site fixes: string, working buttons, motion (2026-12-01)
- **Flowing string:** on screens wider than 1200px, the fixed-shape SVG was scaled up and cropped, so the left part of the line fell below the hero. The FlowingString curve is now computed from the hero's real size (ResizeObserver), so it spans the full width at any size. Checked at 1280px and 1920px.
- **Home page:** Option B is now `/`, so the logo link works. Option A moved to `/home-option-a`; Option C stays at `/home-option-c`.
- **Every button and link now works:**
  - Navigation (How it works, Security, Roadmap, Early access, Try it), the hero buttons and the footer links smooth-scroll to section anchors (`#demo`, `#how-it-works`, `#features`, `#security`, `#roadmap`, `#early-access`), landing just below the sticky nav.
  - A nav link style has a hover state.
  - The studio card's Send button scrolls to the demo.
  - "Read the security details" opens a pop-up explaining the detectors, the three-layer firewall and private mode, with a close button and a click-outside-to-close backdrop. The DeBERTa figures are labelled as the model card's, not Intent's.
- **New Roadmap section (Now / Next / Then / Later):** content taken from the brief's real status.
- **Live demo (`TryALine.tsx` code component):** replaces the Framer variant demo.
  - The request box is editable; the three samples fill it.
  - The model choice is remembered (Gemini, Claude, ChatGPT or Local; Local says the prompt stays on your machine).
  - The microphone uses the browser's free speech recognition (en-IN) in Chrome and Edge, with a fallback message elsewhere.
  - Ctrl+Enter generates. A live run ticks through Clarify → Enrich → Shield → Deliver, then the prompt types itself out.
  - Detection runs in the browser with the real rules: Aadhaar (Verhoeff), PAN format, cards (Luhn), UPI IDs and emails. Names are only detected in the samples.
  - The pattern-rule firewall blocks instruction-override attempts.
  - The score is still "__/100 in the live version".
- **Early access:** now a real form, with an email input (required, type=email) and a submit-button component with Sending, Success and Error states. **No destination is set yet**, so submissions have nowhere to go until you choose one.
- **Motion:**
  - Parallax at about 0.88× on the hero text; off on phone. (The 0.92× parallax on the pillar visuals was removed on 2026-12-01: on the live desktop site it pushed each card down over the next pillar's text.)
  - Staggered scroll-in on the problem statements, extras, security cards, roadmap cards and studio steps.
  - The pillar visuals slide in from alternating sides; the early-access card scales in.
  - Cards lift on hover.
- Re-published to the hidden link (latest version ac1f75466) and checked live:
  - the string fits and moves;
  - all anchors exist and every link scrolls to the right section;
  - the demo works (samples, model choice, typed text with masking, injection blocked);
  - the pop-up opens and closes;
  - the parallax is active.
- Local tools updated for the new `/` home page. Re-mirrored and checked on localhost at desktop and phone widths.

## Done


### Hero swarm build (2026-12-01)
The hero is now built live by a swarm of named cursors, adapted from the Swarm Rebuild spec but scoped to the hero only.
- **Where:** Framer code file `HeroSwarm.tsx`, instance "Hero swarm (cursor build)" (sdprP6v72) inside the Hero section. Nothing outside the hero is scanned or hidden. The nav stays visible and usable.
- **On load:**
  - A forest-green (#0B3D2E) scan screen shows the Intent mark in a pulsing glass tile.
  - 14 cursors (8 under 640px) orbit it in three flocks for 1.9s.
  - The scan screen is server-rendered, so the hero never flashes before it.
- **Build:**
  - The hero's 26 layers (boxes, media, text) are hidden without moving the layout.
  - Agents (Ada, Bo, Cyd…) fly to each layer and draw a selection frame with handles and a size label, then fill it and type the text with a caret.
  - Rulers, a red build line and dotted guides show while they work. The toolbar shows progress, speed (1×/2×/4×) and skip (×).
  - Esc also skips.
- **Hero-only changes to the spec:**
  - Layers already on screen below the build line finish after 1.2s of idle.
  - Any click, tap, key or focus inside the hero finishes the build at once, so the live demo is never half-built while in use.
  - There is no Tour button; the toolbar shows Replay once done.
- **After the build:** cursors trail the mouse and ring around it while it rests, but only inside the hero. Once the hero is mostly scrolled past (or × is pressed), they fly off the side edges. The swarm, toolbar and styles are then removed for good; no cursor appears anywhere else on the site.
- **Reduced motion:** with `prefers-reduced-motion`, nothing runs and the hero shows as normal.
- Re-published to the hidden link (version b23f204f2). Checked live:
  - scan, then build, then done ("Rebuilt 26 layers");
  - the mouse ring;
  - the exit and full cleanup (no `sr-` nodes or hidden text left);
  - phone at 375px;
  - the demo still masks PAN after an interrupted build;
  - no console errors.
- The local copy (`site-local/`) was re-mirrored.
### Phase 0
- Repository at `Documents\intent` with `README.md`, `.gitignore` and this file. Git initialised.
- Framer connector checked. New Framer project "Intent": https://framer.com/projects/D9ataMpNpt0r4GHgS7aV
- Framer desktop app installed with winget, using the official Framer B.V. package and a verified installer hash.

### Phase 1
- Proposed site structure (see below).
- Built three wireframe options for the Home page in Framer. Each one has Desktop (1200), Tablet (810) and Phone (390) breakpoints:
  - **Option A, Classic stack** (page `/`, named "Home – Option A"): centred hero with a product-shot placeholder. Then the problem cards, the 5-step grid, the worked example (before and after), a 6-card feature grid, the data shield list with a masking-visual placeholder, team chips, early access, and the footer.
  - **Option B, Product-first split** (`/home-option-b`): the hero text sits beside a mock-up "Try it" panel that shows the worked example (sample data). Then a problem strip, the 5 steps as a timeline next to a sticky heading, three alternating pillar rows, extra cards, a security band, an early-access card, and the footer.
  - **Option C, Story walkthrough** (`/home-option-c`): left-aligned editorial layout with a large opening statement and three short facts. Then the problems as a numbered narrative, a 5-step table that follows the worked example, the final prompt Gemini receives, a three-pillar index, the security spec list, audience plus early access, and the footer.
- Neutral wireframe styles live in an Assets folder called "Wireframe styles": 5 grey colours and 6 text styles (Inter, plus Geist Mono for prompt samples).
- Every page has a banner that says it is a neutral mock-up. The score is shown as "__ / 100" and no measured numbers are used anywhere.

## Proposed site structure

1. **Home**: hero, the problem, how it works (5 steps), worked example, features, data shield, who it's for, early access.
2. **How it works**: the five steps in depth, the worked example and the other test cases (refund with PAN, blocked injection).
3. **Security and privacy**: detectors and their validation rules, the three-layer firewall, local Ollama private mode, and the model-card figures, clearly labelled as the model card's.
4. **Try it**: the demo page (Phase 3), with a "Demo mode, sample data" badge.
5. **Roadmap**: what's done, what's next, and future ideas (browser extension, team prompt library, on-premise edition).
6. **Early access**: a small form page. The same call to action also appears at the end of Home.

Contact lives in the footer and on the Early access page, not on a separate page, so there is one less page to maintain.

## Known wireframe limits

- On phones the navigation links are hidden and only the logo and the "Try it" button show. A proper menu drawer comes in Phase 2.
- Nav and footer links aren't connected to pages yet, because those pages don't exist.
- Each option has its own nav and footer. Once you pick a layout, they move into one shared layout template.
- Framer's linter reports "siblings too close" with negative spacing on many stacks. The screenshots at every breakpoint show no overlap, so these look like stale measurements. I'll check them again in Phase 2.

## Your feedback so far

- Build Framer in "Claude edit mode": computer-use takeover of the Framer desktop app while you watch. Edits go through the connector.
- No brand assets yet. Friendly-professional tone.
- **Phase 1 gate (2026-11-30):** you like **Option B**. Use wisprflow.ai as a reference for *some* motion, but not as much. Specifically wanted: a scroll section where a picture slides into view with a message bar on it, where you type a request and watch a better prompt get generated. You will send colour palettes and want to be asked which pictures are needed.

## Wispr Flow reference notes

Patterns seen on wisprflow.ai:
- Big display headline, with messy speech text flowing in a curved ribbon behind it.
- A photo card that scales into view while scrolling.
- **Pinned scroll story:** a step list on the left; on the right, a photo with a message bar on it. Messy text types in, filler words get highlighted, then it turns into a clean message.
- Formal/casual tone toggle, language ticker, testimonial cards, FAQ accordion.

Proposed for Intent (restrained): a pinned "Prompt studio" scroll story that replaces B's timeline; a "Try a line" bar with preset requests (sample data); a shield reveal showing fake values turning into tags; light fade-ins. Motion level and pictures to be confirmed.

## Open questions

- Where should early-access sign-ups go? Framer's free plan allows one email recipient, or a webhook.

- Does the Ember restyle work? Keep the animated hero background, or switch to a calmer still gradient?
- Pictures: desk photos (or OK for free stock), logo, plain AI names or brand marks.
- Firewall rule-based layer: the proposal is a fast, conservative pre-filter that blocks only obvious attacks (confirm before Phase 5).

## Next step

Once palettes and photos arrive: build 2 or 3 visual directions (colour, type, buttons, cards), apply the chosen one to Option B, write the full copy, and add a phone menu drawer. Option A and Option C pages stay until you agree to delete them.

### Pillar alignment fix (2026-12-01)
- On the live desktop site, the "Company context" and "Data shield" rows looked misaligned: the parallax on the pillar cards shifted each card down over the next row's text.
- Removed the parallax from the three pillar cards on every breakpoint. They keep their slide-in from alternating sides.
- Re-published (version 3c72a582b). Checked at 1440px at three scroll positions: each text column and its card now share the same vertical centre.

### "How it works" card types like an agent (2026-12-01)
- The studio card's message bar is now a live conversation, made with a new code component, `AgentThread.tsx` (instance "Agent thread (typed)" inside the Prompt studio card component, with one step per variant).
- Each step adds its new lines one letter at a time, with a single blinking text caret. There are no cursors or swarm.
  1. You type the rough request.
  2. Intent types its question ("Which industry is the client in?"), then you type the answer.
  3. Intent types the company fact it added.
  4. Intent types the masking line.
  5. Intent types the expert prompt, then the clean-answer line.
- Your lines are in mono and Intent's are in labelled bubbles: Intent asks, Company context, Data shield, Expert prompt, Clean answer.
- Typing only plays going forward. Scrolling back up shows earlier steps instantly, and if you skip ahead, the steps in between appear at once.
- Space for untyped text is reserved, so nothing jumps.
- When the thread is longer than the card, the oldest lines slide up under a soft fade, so the header stays visible.
- With reduced motion the text shows at once.
- The old static input line, chips and prompt block are hidden, not deleted.
- Re-published (version c36839f89). Checked live at 1440px (steps 1, 2 and 5) and at 375px (step 2): letters type one by one, there is exactly one caret on the page, and there are no console errors.

### Localhost walkthrough video (2026-12-01)
- `media/intent-localhost-walkthrough.mp4`: 60s, 1440×900, recorded from the local copy at http://localhost:8080 in a clean Chrome window (temporary profile, no extensions).
- Shows:
  - the loading/scan screen with the cursor swarm, the toolbar switched to 2×, and the hero being built;
  - the mouse trail and ring;
  - the live demo: Refund with PAN, masked, and an injection attempt, blocked;
  - the five "How it works" steps typing in the agent thread;
  - the pillars;
  - the security section and its pop-up;
  - the roadmap;
  - early access, with an example email typed but not submitted.
- The page area was captured with ffmpeg gdigrab and the tour driven by a script (DevTools for scrolling, real mouse moves and clicks). The 64s raw take was trimmed to start on the scan screen and sped up about 1.07× to fit 60s, with a short fade-out at the end.

### Side waves in "How it works" (2026-12-01)
- Based on the user's reference image: layered, wavy colour bands grow in from the left and right edges and fade into the page.
  - Left: pale sage to deep forest, warming to amber further down the section.
  - Right: amber at the top, cooling to green.
  - Thin light lines separate the bands.
- New code component `SideWaves.tsx`, instance "Side waves (wide screens)" (ePBS4A90v), placed only in the How it works section. The section content was raised to zIndex 1 so it sits above.
- Behaviour:
  - The bands drift slowly (about 30fps, only while the section is on screen).
  - Off for reduced motion.
  - Only drawn when each side margin is at least 150px (wide desktop screens); hidden on the tablet and phone breakpoints.
- Controls: content width, overlap, sage, forest and amber colours, intensity, drift on or off.
- Re-published (version c43ca2c79) and checked at 1900px.
- Smooth start and end: the waves now fade in over about 320px at the top of the section and fade out the same way at the bottom, using an eased curve, so they no longer cut off. The fade length can be set with the "Edge fade" control. Re-published (version 7385215ab).

### Vercel deployment (2026-12-01)
- The previous Vercel project "intent" was deleted with the user's approval. It was created from the GitHub repo, which has no website files, so it served 404s.
- A new Vercel project "intent" serves the website: https://intent-amber-eight.vercel.app
  - It is built with `tools/build_vercel.py`: a static copy of `site-local/` plus a `vercel.json` that adds CDN fallback rewrites and serves `.mjs` as JavaScript.
  - It was deployed with the Vercel CLI from `dist-vercel/` and is not linked to Git, so pushes don't overwrite it.
- Checked live:
  - the swarm build runs, and the demo, agent thread and side waves are present, with no console errors;
  - the CLI's local `.env.local` (Vercel token) is not served (404).
- `dist-vercel/` and `.vercel/` are git-ignored.
- Fix (same day): the site briefly showed 404 again.
  - Cause: `vercel link` had also connected the project to the GitHub repo, because `dist-vercel/` sits inside it. The next README push auto-deployed the repo (no website files) to production.
  - Fixed with `vercel git disconnect` and a production redeploy from `dist-vercel/`. Git shows "Not connected", so pushes to GitHub no longer change the live site.
  - Re-checked: the home page returns 200, the swarm build runs, and `.env.local` is not served.

### Intent Studio: the real engine on the website (2026-12-01, in progress)
Plan, by phase:
1. Engine web API
2. Studio panel
3. Host the engine online
4. Connect and deploy
5. Test and document

- **Phase 1, done:** `web_api.py`, a new file in the engine repo (`Documents\intent-engine`, from SoAkeD1/intent). It uses only the standard library and calls the same `pipeline.run` as the CLI and desktop app.
  - `GET /api/health`
  - `POST /api/improve`, which returns `needs_answers`, `done` or `blocked`.
  - Protections: a CORS allow-list, a per-IP rate limit (12 per 5 min), a 1,500-character cap, one run at a time, and request text is never logged. The vault of real values never leaves the server; the restored prompt goes only back to the person who sent it.
  - Tested: questions; answers (score 35 to 91, name masked); attack blocked; too-long input refused; foreign origin 403; rate limit 429.
- **Phase 2, done:** code component `IntentStudio.tsx` in a new home-page section "Studio" (`#studio`), placed after How it works. The nav "Try it" button now goes to `#studio`.
  - The panel has: engine status, a textarea with examples, a target choice (Claude, ChatGPT, Gemini, Coding agent, Local model), a progress stepper, question inputs, firewall/masking/knowledge chips, before/after score bars, the typed-out prompt with masked and with-your-values views, Copy, and clear offline or blocked messages.
  - Verified end to end in headless Chrome on the localhost copy: questions, then answers, then the prompt (score 35 to 69).
- **Finding:** browsers block a public https site from calling an engine on the visitor's own PC (127.0.0.1). Chrome's local-network rule needs a permission prompt, and the Claude browser pane refuses outright. So the public site needs the engine hosted online.
- **Phase 3, waiting on a decision:** a Hugging Face Space (free, always on, Gemini key as a secret) or this laptop plus a tunnel.
- Published to the hidden Framer link (9bb55de90). Deployed to Vercel on 2026-12-01 together with the install section (below). On the public site it shows "Engine offline" until Phase 3; it works on the localhost copy while the engine runs on this laptop.
- Removed the footer note under the Studio ("This runs the real Intent engine…").

### Install section: `npx skills add SoAkeD1/intent` (2026-12-01)
- **What:** a new home-page section "Install skill" (`#install`), placed right after the Studio. It shows the one-line install of the `/intent` agent skill from the engine repo's README.
- **Built as:** code component `InstallSkill.tsx`.
  - A blue-to-amber gradient card (the user's reference colours) with deep-ink text, a dot grid and soft glows.
  - A frosted terminal that types the command when scrolled into view, then shows the real `npx skills add` output lines.
  - A Copy command button, three steps (paste → restart your agent → type `/intent`), and "Works with" chips.
  - First version used the dark green of the Security section; changed to the pastel gradient at the user's request.
- **Hover effect** (mouse and trackpad only):
  - Over the command the cursor becomes a ring that follows smoothly, and a dashed amber line points from it to a side popup.
  - The popup explains the skill in three boxes: catches hidden instructions, masks personal data, writes model-ready prompts.
  - It opens below the cursor so the command stays visible, and flips left near the right edge.
  - Touch screens get a "What does /intent do?" toggle instead.
- **Footer:** the first-use footnote was removed. Its height was kept as empty space so the popup keeps its position.
- **Checks:** desktop, tablet and phone screenshots; a real mouse hover and Copy on the Framer link and on Vercel.
- The skill itself is installed in this repo for Claude Code: `.claude/skills/intent/SKILL.md`, pinned in `skills-lock.json`.

### Voice to prompt in the Studio (2026-12-02)
- **Speak instead:** a button under the textarea.
  - While recording: a live waveform and a timer (30 s max).
  - Stop & improve sends the audio to the engine's local Whisper (`openai/whisper-base` on the RTX 5060). The text is typed into the box and the improvement runs on its own.
  - A "From your voice · Ns" tag shows the result came from voice.
- **Spoken answers:** each clarifying question has its own mic. Use answer fills only that box and doesn't continue, so the person can edit first.
- **Engine side:** `POST /api/transcribe` in `web_api.py`.
  - The browser converts the recording to 16 kHz mono PCM; the server runs Whisper.
  - Same protections as `/api/improve`: allow-list, rate limit, size cap, one run at a time. Audio is never stored or logged.
- **Tested:**
  - A 5 s spoken clip transcribed word for word in about 1 s.
  - Headless Chrome with a fake microphone on the localhost copy: record, transcript, then Intent's questions. Speaking into a question box filled only that box.
- Deployed to Vercel (the engine is still offline there until Phase 3).

### Intent CLI installer, setup guide and README rewrite (2026-12-02)
- **One-step installer:** `tools/install-intent-cli.ps1`. It installs Python 3.11 and Git if missing, clones SoAkeD1/intent, creates a venv outside OneDrive, picks CUDA 12.8 or CPU PyTorch, and installs requirements (plus the real `transformers`). It installs Ollama and pulls a model sized to the GPU (with retries), warms the Hugging Face models, builds the knowledge index, runs the tests and sets `INTENT_HOME`.
  - Tested end to end into a fresh folder: 8/8 steps, CUDA available, `qwen2.5:7b`, 11 passed. A smoke test blocked an attack and masked data. The test folders were deleted afterwards.
  - Fix found while testing: the mask example in the guide now uses the longer sentence that reliably shows `<PAN_1>` (the short one let the name model tag the PAN as an organisation).
- **Guide:** `docs/INTENT_CLI_SETUP.md`, covering the one-step command, options, what to try, extras, manual steps, troubleshooting and how to uninstall.
- **README rewrite:** a "What's new" section, a full page tour in site order, new screenshots of the Studio result, voice, spoken answers, the install section and its hover popup (captured from the running local copy), how the Studio connects to the engine and why the demo runs on localhost, measured numbers instead of "planned", and the updated stack and roadmap.
- **Found:** the Studio example "refund mail for Rahul Mehta, PAN ABCDE1234F…" uses an invalid PAN (4th letter D is not a holder type), so the engine correctly leaves it unmasked. The example should use a valid test PAN such as ABCPE1234F.
