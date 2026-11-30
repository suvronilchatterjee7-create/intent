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

## Done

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

- Does the Ember restyle work? Keep the animated hero background, or switch to a calmer still gradient?
- Pictures: desk photos (or OK for free stock), logo, plain AI names or brand marks.
- Firewall rule-based layer: the proposal is a fast, conservative pre-filter that blocks only obvious attacks (confirm before Phase 5).

## Next step

Once palettes and photos arrive: build 2 or 3 visual directions (colour, type, buttons, cards), apply the chosen one to Option B, write the full copy, and add a phone menu drawer. Option A and Option C pages stay until you agree to delete them.
