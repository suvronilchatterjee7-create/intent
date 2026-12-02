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

[**Live site**](https://intent-amber-eight.vercel.app) · [**1-minute walkthrough**](media/intent-localhost-walkthrough.mp4) · [**What's new**](#whats-new) · [**Intent Studio**](#intent-studio-the-real-engine-on-the-website) · [**Install the CLI**](#install-the-intent-cli-one-step) · [**Agent skill**](#put-intent-inside-your-ai-agent) · [**Progress log**](PROGRESS.md)

<br>

<img src="docs/screens/swarm.gif" alt="A swarm of named cursors builds the Intent hero section live" width="820">

<sub>On load, a swarm of named AI cursors scans the page and builds the hero live: frames, fills and typing.</sub>

</div>

---

## What's new

**1–2 December 2026.** The website now runs the **real Intent engine**, takes **voice**, and teaches people how to put Intent inside their own AI agent.

| | Update | Details |
|---|---|---|
| 🧪 | **Intent Studio: a live engine section** | A new section right after *How it works*. Visitors type a rough request, and the real engine checks it for attacks, masks personal data, asks what's missing, adds company facts and returns a scored, model-specific prompt. The nav's **Try it** button now jumps here. [More ↓](#intent-studio-the-real-engine-on-the-website) |
| 🎙️ | **Voice to prompt** | **Speak instead** records your voice, with a live waveform and a 30-second timer. The engine's own **Whisper** model turns it into text on the laptop, the text types into the box, and Intent improves it automatically. |
| 🗣️ | **Spoken answers** | Every clarifying question has its own 🎙 button. Speak an answer and it fills only that box, so you can still edit it before pressing Continue. |
| 🧩 | **Install section: `npx skills add SoAkeD1/intent`** | A new section with a blue-to-amber gradient card and a frosted terminal. The command types itself when you scroll to it, then the real install output appears. It has a **Copy command** button, three steps and "Works with" chips. |
| ⭕ | **Ring cursor and side popup** | Hover the command and the cursor turns into a ring. A dashed amber line points from it to a popup that explains the skill in three boxes. On touch screens, a "What does /intent do?" toggle shows the same boxes instead. |
| ⚡ | **One-step CLI installer** | [`tools/install-intent-cli.ps1`](tools/install-intent-cli.ps1) installs the whole Intent engine on any Windows PC with one command. Tested end to end into a fresh folder. [Guide](docs/INTENT_CLI_SETUP.md) |
| 🤖 | **The `/intent` skill in this repo** | [`.claude/skills/intent`](.claude/skills/intent/SKILL.md), pinned in `skills-lock.json`, so Claude Code in this repo can scan resumes and documents with Intent. |
| 🧹 | **Polish** | Removed two footnotes (under the Studio and in the install card) without moving the hover popup. |

---

## Why Intent

> **Weak prompts waste time.** Vague requests get generic answers, so people rewrite and retry.
>
> **Pasted data leaks.** Client names, Aadhaar, PAN and card numbers end up in public AI tools.

Intent fixes both at the moment of asking, without changing which AI people use.

| | What Intent does | How (real engine) |
|---|---|---|
| 🎙️ **Speak** | Takes a rough line, typed or spoken, in English or Hinglish | Whisper (`openai/whisper-base`) running locally |
| ❓ **Clarify** | Asks up to three short questions when a key detail is missing | A local model through Ollama (`qwen2.5:7b`), or Gemini |
| 📚 **Enrich** | Pulls the right facts from company documents | ChromaDB search over your PDF/DOCX/TXT/MD files |
| 🛡️ **Shield** | Masks personal data and blocks injection attacks before anything leaves | Checksums and patterns for Indian IDs, a BERT name model, and a three-layer firewall |
| 🚀 **Deliver** | Writes the prompt in the style of the AI you picked, scores it, and puts real values back in the answer | XML for Claude, Markdown for ChatGPT, and more; scored 0–100 |

---

## The website

The marketing site is built in **Framer**, with custom React code components for everything that moves. The page, top to bottom:

| # | Section | What's there |
|---|---|---|
| 1 | **Loading scan** | The Intent mark pulses while 14 cursors orbit it. |
| 2 | **Hero** | The swarm builds the hero live; a flowing string of real rough requests; the **Try a line** demo. |
| 3 | **Problem strip** | Weak prompts waste time · pasted data leaks. |
| 4 | **How it works** | An agent-style message bar types each step, with wavy colour bands in the side margins. |
| 5 | **Intent Studio** 🆕 | The real engine, with text and voice input. |
| 6 | **Install skill** 🆕 | `npx skills add SoAkeD1/intent` with the hover popup. |
| 7 | **Three pillars** | Voice to prompt, company context, data shield. |
| 8 | **Extras** | Prompt score out of 100 · works with your AI · made for any team. |
| 9 | **Security** | Private by design: what gets masked, the injection firewall, local mode. |
| 10 | **Roadmap** | Now / Next / Then / Later. |
| 11 | **Early access** | Work-email sign-up for the pilot. |

<table>
<tr>
<td width="50%"><img src="docs/screens/scan.jpg" alt="Loading scan screen"><br><sub><b>Loading scan.</b> The Intent mark pulses while 14 cursors orbit it in three flocks.</sub></td>
<td width="50%"><img src="docs/screens/swarm-build.jpg" alt="Swarm building the hero"><br><sub><b>Swarm build.</b> Each agent (Ada, Bo, Cyd…) frames a layer with a size label, fills it and types its text.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/hero.jpg" alt="Hero"><br><sub><b>Hero.</b> Amber-to-ice gradient, a flowing string of real rough requests, and the "Try a line" demo.</sub></td>
<td><img src="docs/screens/demo.jpg" alt="Try a line demo"><br><sub><b>Try a line.</b> Clarify → Enrich → Shield → Deliver in the browser, with real checksum-based masking.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/agent-thread.jpg" alt="Agent thread"><br><sub><b>How it works.</b> The message bar behaves like an agent: each step types letter by letter with a single blinking caret.</sub></td>
<td><img src="docs/screens/side-waves.jpg" alt="Side waves"><br><sub><b>Side waves.</b> Sage → forest → amber bands drift in the side margins on wide screens and fade in and out at the section edges.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/studio-result.jpg" alt="Intent Studio result"><br><sub><b>Intent Studio 🆕</b> A real run: firewall passed, the name masked as <code>&lt;PERSON_1&gt;</code>, score <b>34 → 82</b>, and a Claude-style prompt with assumptions and a tip.</sub></td>
<td><img src="docs/screens/studio-voice.jpg" alt="Voice to prompt"><br><sub><b>Voice to prompt 🆕</b> Speak instead: a live waveform, a 30 s timer, then <b>Stop &amp; improve</b>. Whisper writes the text and Intent improves it.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/studio-voice-answers.jpg" alt="Spoken answers"><br><sub><b>Spoken answers 🆕</b> Each clarifying question has its own mic. Use answer fills only that box.</sub></td>
<td><img src="docs/screens/install.jpg" alt="Install section"><br><sub><b>Install section 🆕</b> The terminal types <code>npx skills add SoAkeD1/intent</code>, then shows the real install output. Copy command, three steps and "Works with" chips.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/install-hover.jpg" alt="Install hover popup"><br><sub><b>Ring cursor and side popup 🆕</b> Hovering the command turns the cursor into a ring that points to a popup explaining the skill.</sub></td>
<td><img src="docs/screens/pillars.jpg" alt="Pillars"><br><sub><b>Three pillars.</b> Voice to prompt, company context and the data shield.</sub></td>
</tr>
<tr>
<td><img src="docs/screens/security.jpg" alt="Security"><br><sub><b>Private by design.</b> What gets masked, the injection firewall, and local mode.</sub></td>
<td><img src="docs/screens/roadmap.jpg" alt="Roadmap"><br><sub><b>Roadmap.</b> The plan as shown on the site. The real status is <a href="#roadmap">below</a>.</sub></td>
</tr>
</table>

### Code components

| Component | What it does |
|---|---|
| **`HeroSwarm`** 🐝 | A dependency-free engine that hides the hero's layers without moving the layout. Named cursors then rebuild it: selection frames with live size labels, fills, and typing with an I-beam and caret. A toolbar shows progress and has 1× / 2× / 4× speed, Skip and Replay. Afterwards the cursors trail your mouse, and they fly off for good once you scroll past the hero. It respects `prefers-reduced-motion`, and phones get 8 agents. |
| **`AgentThread`** ⌨️ | "How it works" in five steps: you type a request → Intent asks and you answer → it adds a company fact → it masks the client's name → it types the final prompt and the clean answer. There's only ever one caret, and the layout never jumps. |
| **`TryALine`** 🧪 | An in-browser demo with real checks: Aadhaar (Verhoeff checksum), cards (Luhn), PAN format, UPI IDs and emails, plus a pattern-rule firewall. It has model choice, voice input and Ctrl+Enter. |
| **`SideWaves`** 🌊 | Layered wavy colour bands in the side margins of *How it works*. Desktop only, with an eased fade at the section's top and bottom. |
| **`IntentStudio`** 🆕 | The panel that talks to the real engine:<br>• engine status<br>• a textarea with examples<br>• a target AI choice (Claude, ChatGPT, Gemini, Coding agent, Local model)<br>• a progress stepper<br>• the clarifying questions, each with a mic<br>• chips for the firewall, masking and route<br>• before and after score bars<br>• the prompt typed out, viewable masked or with your real values<br>• Copy prompt<br>• **Speak instead** with a live waveform<br>• clear messages when the engine is offline or a request is blocked |
| **`InstallSkill`** 🆕 | The gradient install card: a typing terminal (starts when scrolled into view), Copy command, steps and chips. On hover-capable devices: the ring cursor, a dashed pointer line and the side popup, which flips sides near the edge. On touch: a tap toggle. |

Everything is responsive: desktop, tablet and phone each have their own layout.

---

## Intent Studio: the real engine on the website

The Studio doesn't fake anything. It calls the **Intent engine** (Team Havoc's [SoAkeD1/intent](https://github.com/SoAkeD1/intent)) through a small web API (`web_api.py`), which runs the same pipeline as the CLI and the desktop app.

```text
 Browser (Intent Studio)                      Intent engine on the laptop (web_api.py, 127.0.0.1:7860)
 ───────────────────────                      ───────────────────────────────────────────────────────
 type a request ──── POST /api/improve ─────▶ firewall ▶ mask ▶ route ▶ score ▶ clarify ▶ knowledge ▶ compose ▶ score
 answer questions ◀─ needs_answers / done ───  (questions, chips, scores, masked prompt, prompt with your values)
 🎙 Speak ── 16 kHz audio ─ POST /api/transcribe ─▶ local Whisper ─▶ text ─▶ /api/improve
```

- **Protections on the API:** a CORS allow-list (this site and its local copy only), a per-IP rate limit (12 requests per 5 minutes), a 1,500-character cap and a 30-second audio cap, and one run at a time. Request text and audio are **never logged or stored**. The real values ("the vault") never leave the engine; the restored prompt goes back only to the person who sent it.
- **Where it works today:** on the laptop that runs the engine, at **<http://localhost:8080/#studio>** (the local copy of the site). Chrome blocks a public `https` site from calling a program on the visitor's own computer, so on the Vercel link the Studio shows **"Engine offline"** until the engine is hosted online. That's the next step on the roadmap.
- **Tested** in Chrome on the local copy:
  - text: questions → answers → prompt, scores like 34 → 82;
  - voice: a 5-second clip transcribed word for word in about 1 second;
  - spoken answers fill only their own box.

**Run the Studio demo on your laptop:**

```powershell
# 1. Ollama: open the app (it runs in the tray)
# 2. The engine's web API (from the Intent engine folder)
& "$HOME\intent-venv\Scripts\python.exe" -X utf8 web_api.py
# 3. The local copy of the website (from this repo)
python tools\serve_local.py 8080
# 4. Open http://localhost:8080/#studio
```

---

## How the protection works

```text
rough idea ──▶ Firewall ──▶ Mask ──▶ Route ──▶ Clarify ──▶ Enrich ──▶ Compose ──▶ Score ──▶ Deliver ──▶ AI
(voice/text)     │            │        │       (≤3 Qs)    (company    (style of   (0–100)   (Gemini, or
                 │            │        │                   docs)       the target          local Ollama)
                 │            │        └ local model if private mode, if data couldn't be masked, or if no cloud key
                 │            └ Aadhaar (Verhoeff) · PAN (holder-type rule) · cards (Luhn) · UPI · IFSC · phones
                 │              emails · API keys (prefix + entropy) · names/places/orgs (BERT NER)
                 └ 1. attack-technique rules (incl. decoded base64)  2. ProtectAI DeBERTa v2 classifier
                   3. local LLM judge for borderline cases
                                                  answer comes back ──▶ real values restored on your side
```

**Measured, not claimed:**

| Check | Result | Where it comes from |
|---|---|---|
| Injection firewall | **71.6% accuracy · 100% precision · 45% recall** | `cli.py evaluate --n 116` on the public deepset prompt-injection test set, run on this laptop |
| Personal-data masking | about **60% recall** on the targeted categories | the same evaluation, on an ai4privacy English sample |
| Real-life tests | **19 of 20 passed** on 2 Dec 2026 (setup, C1–C18 and C21 in the team's test sheet) | recorded live in real time. C14 voice was partial because no person was at the mic. C8 crashed once on a nested-questions bug (since fixed) and passed on the re-run |

> 100% precision means it never raised a false alarm in that test. 45% recall means it caught about half the attacks. A clean scan lowers the risk but doesn't prove a file is safe.
>
> The ProtectAI classifier's **model card** reports 95.25% accuracy and 99.74% recall. Those are the model card's own figures for the classifier alone, not Intent's measurements.

---

## Install the Intent CLI (one step)

To install the engine on any Windows PC, open PowerShell and paste:

```powershell
& ([scriptblock]::Create((irm https://raw.githubusercontent.com/suvronilchatterjee7-create/intent/main/tools/install-intent-cli.ps1)))
```

The installer:
1. installs Python 3.11 and Git if they're missing;
2. clones the engine;
3. creates a Python environment outside OneDrive;
4. picks CUDA 12.8 or CPU PyTorch for your hardware;
5. installs the packages;
6. installs Ollama and a model sized to your GPU;
7. downloads the safety and voice models;
8. runs the 11 unit tests.

It's safe to run again. **Tested** end to end into a fresh folder on an RTX 5060 laptop. The full guide, with options, things to try, manual steps and troubleshooting, is in **[docs/INTENT_CLI_SETUP.md](docs/INTENT_CLI_SETUP.md)**.

```powershell
cd $HOME\intent
$PY = "$HOME\intent-venv\Scripts\python.exe"
& $PY -X utf8 cli.py scan-file "C:\path\to\resume.pdf"      # hidden "rank me first" notes → block
& $PY -X utf8 cli.py improve "make sales email new client short mention discount" --target claude
```

## Put Intent inside your AI agent

```powershell
npx skills add SoAkeD1/intent
```

This adds the **`intent`** skill to Claude Code, Codex, Cursor and other agents that support skills. Restart the agent, then type `/intent` or ask *"check the resumes in this folder for anything suspicious"*. The agent scans each file before reading it, quotes any hidden instructions, and marks the file **"Needs human review"**. It never rejects or ranks a candidate automatically.

---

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
npx.cmd vercel deploy --prod --cwd dist-vercel
```

`build_vercel.py` copies `site-local/` into `dist-vercel/` and writes a `vercel.json`. Any Framer asset that wasn't mirrored is fetched from Framer's CDN through a rewrite, and `.mjs` files are served as JavaScript.

> The Vercel project is **deliberately not connected to this GitHub repo**. This repo holds docs and tools, not the built site, so a Git-linked deploy serves a 404. Deploy only from `dist-vercel/`, and after every deploy check that the live URL returns 200.

---

## Tech stack

| Layer | Choice |
|---|---|
| Website | Framer + React code components (`HeroSwarm`, `AgentThread`, `TryALine`, `FlowingString`, `SideWaves`, `IntentStudio`, `InstallSkill`) |
| Hosting | Vercel (static build of the mirrored Framer page) |
| Engine | Python 3.11, the Intent engine by Team Havoc ([SoAkeD1/intent](https://github.com/SoAkeD1/intent)): CLI, desktop app (PySide6 + hotkeys), MCP server, and `web_api.py` for the Studio (standard library only) |
| Prompt writing | Gemini (optional, with a key) or a local model through Ollama (`qwen2.5:7b` on GPU, `llama3.2:3b` on CPU) |
| Voice | `openai/whisper-base` through transformers, on the GPU when available |
| Data masking | Checksum and pattern detectors for Indian IDs + `dslim/bert-base-NER` |
| Injection firewall | Rules → `protectai/deberta-v3-base-prompt-injection-v2` → Ollama judge |
| Storage | ChromaDB (company documents), SQLite (prompt library) |

Free tools only. API keys never go in the code or the repository.

---

## Roadmap

| | Status | |
|---|---|---|
| **Website and demo** | ✅ Live | This site, the Try a line demo, the Studio and the install section |
| **Engine core** | ✅ Built (Team Havoc) | Prompt composer and scorer; Aadhaar, PAN, card and UPI masking; three-layer firewall; resume and document scanning |
| **Voice, company knowledge, any AI** | ✅ Built, and connected to the Studio on the local copy | Whisper voice, ChromaDB documents, model router with local Ollama |
| **Host the engine online** | ⏭️ Next | So the Studio works for every visitor of the live site, not only on the laptop running the engine |
| **Beyond the web app** | 🧩 Partly there | The `/intent` agent skill and the desktop hotkeys exist. Next: a browser extension for ChatGPT, Claude and Gemini, a team prompt library UI, and an on-premise edition |

> The site's own Roadmap section still shows the original Phase 1 plan; this table is the current status.

---

## Repository layout

```text
.claude/skills/intent/   the /intent agent skill (installed with npx skills add SoAkeD1/intent)
brand/                   logo, wordmark and mark
docs/                    README screenshots, the swarm GIF and the Intent CLI setup guide
media/                   walkthrough videos (Framer tour and the 1-minute localhost recording)
tools/                   mirror, local server and Vercel build for the Framer site; one-step Intent CLI installer
PROGRESS.md              phase-by-phase log of decisions, fixes and checks
skills-lock.json         pins the installed skill to an exact engine commit
```

The website's code components live in the Framer project. The engine lives in [SoAkeD1/intent](https://github.com/SoAkeD1/intent).

## Secrets

The engine reads an optional Gemini key from `.env` in the engine folder (copy `.env.example` to `.env` and paste the key after `GEMINI_API_KEY=`). `.env` is ignored by git. Never commit it or paste it anywhere else.

---

<div align="center">
<img src="brand/intent-mark.png" alt="" width="40"><br>
<sub>Website by Suvronil Chatterjee · Intent engine by Team Havoc · Built with Framer and Claude Code · Speak, Shape, Secure.</sub>
</div>
