# Azure Sec Path

A guided, gamified learning path from Azure fundamentals to the Microsoft **SC-500** labs, built as a single HTML page.

![Dashboard](docs/screenshots/dashboard-dark.png)

| Light theme | Shareable certificate |
|---|---|
| ![Light theme](docs/screenshots/dashboard-light.png) | ![Certificate](docs/screenshots/certificate.png) |

| Bring your own AI | Phone |
|---|---|
| ![AI settings](docs/screenshots/ai-settings.png) | <img src="docs/screenshots/mobile.png" alt="Phone layout" width="260"> |

## Features

- **118 lab rooms** in 17 phases (setup, AZ-900, AZ-104, then every SC-500 section). Rooms unlock one at a time, with step-by-step tasks and a final question.
- **Checkpoint exams** every five rooms. You need 70% to continue, and questions you get wrong come back later.
- **Study room** with the five skill areas, spaced-repetition flashcards and timed practice exams.
- **AI tutor** that knows which lab and step you are on.
- **Progress page**: activity calendar, progress by phase, your notes, and backup/restore.
- **Certificates**: finish every room in a phase to unlock a certificate. Download it as an image and share it on LinkedIn with a ready-made post. Certificates are self-paced study milestones, not official Microsoft certifications.
- **Backup files**: download your progress as a `.json` file and import it on any device.
- **Light and dark theme**, switchable from the header.
- Search across all rooms, keyboard shortcuts, phone layout and reduced-motion support.


## Profiles and progress memory

- On first visit the app asks for a name (and an optional short bio) and creates a profile.
- Each profile keeps its own progress, notes, flashcards and exam results. Several people can share one device: switch or add profiles from the profile button in the header.
- Progress is saved automatically in the browser (localStorage). When the app runs on claude.ai it is also synced to the viewer's own Claude account.
- Progress → Backup lets you download your progress as a file (or copy it as text) and import it on another device. Backups never contain API keys.

## AI tutor: bring your own AI

The tutor, lab answer checking, checkpoint exams and practice exams use the **visitor's own** AI, never the author's.

- **On claude.ai:** the app uses the Claude account of whoever opens it.
- **Running from this repo or a local file:** open Settings → AI tutor, pick a provider and paste your own API key:
  Claude (Anthropic API), ChatGPT (OpenAI API), Gemini (Google AI Studio), OpenRouter, Ollama (local, no key), or any OpenAI-compatible endpoint.
- The key is stored only in your browser (`localStorage`) and sent only to the provider you chose. It is never saved in your progress, never synced, and never committed to this repository.
- For Claude Opus 5.5 and Sonnet 5.5 the app turns on Anthropic's server-side fallbacks, so a refused request is retried on a fallback model.
- With Ollama, start it with `OLLAMA_ORIGINS` set so the browser page is allowed to call it.

## Running it

- **Locally:** open `index.html` in a browser. Everything works offline except the AI features, which need your own AI key (Settings → AI tutor).
- **On claude.ai:** as a Claude artifact the AI features use the viewer's own Claude account, and progress also syncs to it.
- **GitHub Pages:** in the repository, go to Settings → Pages, choose *Deploy from a branch*, branch `main`, folder `/ (root)`. The app is served from `index.html` at `https://<user>.github.io/azure-sec-path/`. GitHub Pages sites are public, even when the repository is private on a paid plan, so only enable this if you want the app public.

## Author

**Ali Hajipour**: [GitHub](https://github.com/Ali-Hajipour) · [LinkedIn](https://www.linkedin.com/in/alihajipour-it)
