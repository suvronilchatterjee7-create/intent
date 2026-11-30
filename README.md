# Intent

**Speak, Shape, Secure.**

Intent is a prompt-writing and data-protection layer that sits between an employee and any AI tool (Gemini, Claude, ChatGPT, or a local Ollama model). You type or say a rough idea in English or Hinglish. Intent asks a few short questions if something is missing, adds company knowledge, masks personal data (Aadhaar, PAN, card numbers, UPI IDs, names), blocks prompt-injection attacks, and then sends a well-structured prompt to the AI you picked. When the answer comes back, it puts the masked values back in.

## Status

Early. Nothing is built in code yet. See [PROGRESS.md](PROGRESS.md) for the current phase and next step.

- Website (Framer): https://framer.com/projects/D9ataMpNpt0r4GHgS7aV

## Run the website locally

The site is designed in Framer. A hidden test copy is published at https://nice-feature-000490.framer.app (served with `X-Robots-Tag: noindex`). To run a local copy:

```powershell
python tools\mirror_site.py
python tools\serve_local.py 8080
```

Then open http://localhost:8080 (it redirects to `/home-option-b`, the chosen Home layout). Both scripts use only the Python standard library. Re-run `mirror_site.py` after re-publishing in Framer to refresh the copy. The downloaded files live in `site-local/`, which git ignores.

## Planned stack

- Website: Framer
- Backend: Python 3.12, FastAPI ("Intent Gateway")
- Prompt engine: Gemini API
- Local / private mode: Ollama
- Data masking: Microsoft Presidio plus custom Indian recognizers (Aadhaar with Verhoeff, PAN format, card with Luhn, UPI)
- Injection firewall: rule-based filter, then ProtectAI DeBERTa v2 classifier, then an Ollama judge
- Storage: SQLite (prompt library), ChromaDB (company documents)

## Secrets

API keys never go in the code or the repository. Once the backend exists, copy `.env.example` to `.env` and fill in your own values. `.env` is ignored by git.
