<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="brand/intent-logo-dark.png">
  <img src="brand/intent-logo.png" alt="Intent" width="260">
</picture>

### Speak · Shape · Secure

**Say it roughly. Send it safely.**

Intent is a prompt-writing and data-protection layer that sits between people and any AI tool.<br>
Type or say a rough idea in English or Hinglish. Intent asks what's missing, adds your company's facts,<br>
masks anything sensitive, blocks prompt-injection attacks, and hands the AI an expert prompt.

[**Live site**](https://intent-amber-eight.vercel.app) · [**1-minute walkthrough**](media/intent-localhost-walkthrough.mp4) · [**Run it locally**](#run-the-website-locally) · [**Progress log**](PROGRESS.md)

<br>

<img src="docs/screens/swarm.gif" alt="A swarm of named cursors builds the Intent hero section live" width="820">

<sub>On load, a swarm of named AI cursors scans the page and builds the hero live: frames, fills and typing.</sub>

</div>

---

## Why Intent

> **Weak prompts waste time.** Vague requests get generic answers, so people rewrite and retry.
>
> **Pasted data leaks.** Client names, Aadhaar, PAN and card numbers end up in public AI tools.

Intent fixes both at the moment of asking, without changing which AI people use.

| | What Intent does | How |
|---|---|---|
| 🎙️ **Speak** | Takes a rough line, typed or spoken, in English or Hinglish | Browser speech recognition (en-IN) in the demo; voice pipeline planned |
| ❓ **Clarify** | Asks up to three short questions when a key detail is missing | "Which industry is the client in?" |
| 📚 **Enrich** | Pulls the right facts from company documents | Price sheets, policies; ChromaDB retrieval planned |
| 🛡️ **Shield** | Masks personal data and blocks injection attacks before anything leaves | Indian PII detectors + a three-layer firewall |
| 🚀 **Deliver** | Sends a structured, expert prompt to the AI you picked, then puts the real values back in the answer | Gemini, Claude, ChatGPT or a local Ollama model |

---

## The website

The marketing site and interactive demo are built in **Framer**, with custom React code components for everything that moves.

<table>
<tr>
<td width="50%"><img src="docs/screens/scan.jpg" alt="Loading scan screen"><br><sub><b>Loading scan.</b> The Intent mark pulses while 14 cursors orbit it in three flocks.</sub></td>
<td width="50%"><img src="docs/screens/swarm-build.jpg" alt="Swarm building the hero"><br><sub><b>Swarm build.</b> Each agent (Ada, Bo, Cyd…) frames a layer with a size label, fills it and types its text. Rulers and a red build line show while they work.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/hero.jpg" alt="Hero"><br><sub><b>Hero.</b> Amber-to-ice gradient, a flowing string of real rough requests, and the "Try a line" demo.</sub></td>
<td><img src="docs/screens/demo.jpg" alt="Live demo"><br><sub><b>Live demo.</b> Clarify → Enrich → Shield → Deliver in the browser. The PAN is caught and masked as <code>&lt;PAN_1&gt;</code>.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/agent-thread.jpg" alt="Agent thread"><br><sub><b>How it works.</b> The message bar behaves like an agent: each step types letter by letter with a single blinking caret.</sub></td>
<td><img src="docs/screens/side-waves.jpg" alt="Side waves"><br><sub><b>Side waves.</b> Layered sage → forest → amber bands drift in the side margins on wide screens and fade in and out at the section edges.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/pillars.jpg" alt="Pillars"><br><sub><b>Three pillars.</b> Voice to prompt, company context and the data shield.</sub></td>
<td><img src="docs/screens/security.jpg" alt="Security"><br><sub><b>Private by design.</b> What gets masked, the injection firewall, and local mode.</sub></td>
</tr>
</table>

### Highlights

- **🐝 Swarm Rebuild hero.** A dependency-free engine (`HeroSwarm`) hides the hero's layers without moving the layout. Named cursors then rebuild it: they draw selection frames with live size labels, fill boxes, and type text with an I-beam and caret.
  - A toolbar shows progress, has 1× / 2× / 4× speed and skip, and offers Replay when done.
  - When the build finishes, the cursors trail your mouse and ring around it while it rests.
  - Once you scroll past the hero they fly off the screen and remove themselves for good.
  - It respects `prefers-reduced-motion`, and any click inside the hero finishes the build at once.
- **⌨️ Agent-style typing.** In "How it works" (`AgentThread`), one rough line becomes an expert prompt in five steps:
  - you type the request;
  - Intent asks a question and you answer;
  - Intent adds a company fact;
  - Intent masks the client's name;
  - Intent types the final prompt and the clean answer.

  There is only ever one caret on the page. Typing only plays going forward, and the layout never jumps.
- **🧪 A real in-browser demo.** `TryALine` runs genuine checks:
  - **Aadhaar** with the Verhoeff checksum;
  - **cards** with the Luhn algorithm;
  - the **PAN** format, **UPI** IDs and emails;
  - a pattern-rule firewall that blocks "ignore previous instructions" attacks.

  It also has model choice, voice input and Ctrl+Enter to generate.
- **🌊 Living details.**
  - A flowing string of Hinglish requests follows a curve fitted to the hero's real size, so it never crops.
  - Layered side waves fill the margins on wide screens.
  - Cards slide in and lift on hover, and the hero text has a gentle parallax.
- **📱 Responsive.** Desktop, tablet and phone each have their own layout. The swarm uses 8 agents on phones, and the side waves hide when there is no room.

---

## How the protection works (planned backend)

```text
rough idea ──▶ Clarify ──▶ Enrich ──▶ Shield ───────────────────────────────▶ Deliver ──▶ AI
 (voice/text)   (≤3 Qs)    (company     │ PII masking                          (model router:
                            docs)       │  • Aadhaar  – Verhoeff checksum       Gemini / Claude /
                                        │  • PAN      – format rule             ChatGPT / Ollama)
                                        │  • Cards    – Luhn                         │
                                        │  • UPI, email, names (Presidio)            ▼
                                        │ Injection firewall                   answer comes back,
                                        │  1. pattern rules                    masked values are
                                        │  2. ProtectAI DeBERTa v2 classifier  restored on your side
                                        │  3. local Ollama judge
```

> The ProtectAI DeBERTa v2 classifier's **model card** reports 95.25% accuracy and 99.74% recall on 20,000 prompts. Those are the model card's own figures, not Intent's measurements; Intent's evaluation comes in a later phase.

---

## Tech stack

| Layer | Choice |
|---|---|
| Website | Framer + React code components (`HeroSwarm`, `AgentThread`, `TryALine`, `FlowingString`, `SideWaves`) |
| Backend *(planned)* | Python 3.12, FastAPI "Intent Gateway" |
| Prompt engine | Gemini API |
| Private mode | Ollama (local models) |
| Data masking | Microsoft Presidio + custom Indian recognizers |
| Injection firewall | Rules → ProtectAI DeBERTa v2 → Ollama judge |
| Storage | SQLite (prompt library), ChromaDB (company documents) |

Free tools only. API keys never go in the code or the repository.

---

## Roadmap

| | Status | |
|---|---|---|
| **Now** | 🟡 In progress | Website and demo: this site and the Try a line demo, running on sample data |
| **Next** | ⏭️ Next up | Backend core: FastAPI gateway, prompt composer and scorer, Aadhaar/PAN/card/UPI masking, three-layer injection firewall |
| **Then** | 🗓️ Planned | Voice, company knowledge and any AI: voice input, ChromaDB documents, model router with local Ollama, a live demo |
| **Later** | 💡 Ideas | Beyond the web app: browser extension for ChatGPT, Claude and Gemini, a team prompt library, on-premise edition |

The live score shows `__/100` until the real scorer exists, and no accuracy or speed numbers are claimed until a real test run produces them.

---

## Install the Intent CLI (one step)

The engine behind Intent (firewall, masking, prompt writer, voice) is Team Havoc's [SoAkeD1/intent](https://github.com/SoAkeD1/intent). To install it on any Windows PC, open PowerShell and paste:

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/suvronilchatterjee7-create/intent/main/tools/install-intent-cli.ps1)))
```

It installs Python 3.11, Git, the engine, the right PyTorch for your GPU or CPU, Ollama with a local model and the safety models, then runs the tests. The full guide, with options, manual steps and troubleshooting, is in **[docs/INTENT_CLI_SETUP.md](docs/INTENT_CLI_SETUP.md)**.

To add Intent to an AI agent (Claude Code, Codex, Cursor): `npx skills add SoAkeD1/intent`.

## Run the website locally

The site is designed in Framer. A hidden test copy is published at <https://nice-feature-000490.framer.app> (served with `X-Robots-Tag: noindex`). To run a local copy:

```powershell
python tools\mirror_site.py
python tools\serve_local.py 8080
```

Then open <http://localhost:8080>. Both scripts use only the Python standard library.
- Re-run `mirror_site.py` after re-publishing in Framer to refresh the copy.
- Downloaded files live in `site-local/`, which git ignores.
- Any asset that wasn't downloaded yet is fetched from Framer's CDN once and cached.

## Deploy to Vercel

The live site at <https://intent-amber-eight.vercel.app> is a static build of the mirrored page:

```powershell
python tools\mirror_site.py
python tools\build_vercel.py
cd dist-vercel
npx.cmd vercel deploy --prod
```

`build_vercel.py` copies `site-local/` into `dist-vercel/` and writes a `vercel.json`. Any Framer asset that wasn't mirrored is fetched from Framer's CDN through a rewrite, and `.mjs` files are served as JavaScript.

## Repository layout

```text
brand/      logo, wordmark and mark
docs/       README screenshots, the swarm GIF and the Intent CLI setup guide
media/      walkthrough videos (Framer tour and the 1-minute localhost recording)
tools/      mirror, local server and Vercel build for the Framer site; one-step Intent CLI installer
PROGRESS.md phase-by-phase log of decisions, fixes and checks
```

## Secrets

Once the backend exists, copy `.env.example` to `.env` and fill in your own values. `.env` is ignored by git.

---

<div align="center">
<img src="brand/intent-mark.png" alt="" width="40"><br>
<sub>Built with Framer and Claude Code · Speak, Shape, Secure.</sub>
</div>
