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
- **Step guides**: every task explains *what this does*, and over 100 tasks show real screenshots from Microsoft Learn (click to enlarge). Screenshots ship with the app, so they work offline and no outside site learns which lab you are on.
- **Fixed-answer final questions**: every room ends with a question whose answer you find in your own Azure tenant (an ID, a setting, a command output). It is checked instantly in the browser, no AI needed, with a *Where do I find it?* hint.
- **Checkpoint exams** every five rooms. You need 70% to continue, and questions you get wrong come back later.
- **Study room** with the five skill areas, spaced-repetition flashcards and timed practice exams.
- **Terms**: a searchable glossary of 102 SC-500 terms with exam tips, filters by skill area, a "learned" tracker and a 10-term quiz.
- **Exam simulator**: works offline with a bank of 89 questions written for this app (not real exam questions). Full (50 questions, 100 min) and half simulations, plus a 10-question drill for each skill area with answers shown as you go. Single-answer, "choose two" and yes/no statement questions, mark for review, a review screen, a score out of 1000 with a 700 pass mark, a breakdown by skill area and explanations for every answer.
- **AI tutor** that knows which lab and step you are on.
- **Progress page**: activity calendar, progress by phase, your notes, and backup/restore.
- **Badges**: 18 badges, each with its own emblem (shape, colours and picture), and bronze, silver or gold rims for badge series. Your latest badges sit in a card at the top of the Progress page, and "Show all badges" opens a badge cabinet where locked badges show greyed out with progress towards each one.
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

## Security and privacy

- **No third-party code.** The app is one HTML file with no libraries, frameworks or package dependencies, so there are no third-party components that could carry known vulnerabilities (CVEs) to track or patch.
- **No outside requests on load.** The Inter and Inter Tight fonts are embedded in the page (SIL Open Font License 1.1, © The Inter Project Authors), so visitors' browsers never contact Google Fonts or any tracker. The only network calls are the ones you make to the AI provider you chose.
- **Content Security Policy.** This copy of `index.html` carries a strict policy: only the page's own script (pinned by SHA-256 hash) can run, and injected scripts and inline event handlers are blocked. After editing `index.html`, run `python3 scripts/add_csp.py` to refresh the hash.
- **Untrusted data is never treated as code.** AI answers, imported backups and synced progress are shown as plain text. Imported and synced progress is checked field by field, and anything unexpected is dropped.
- **API keys** stay in your browser's `localStorage` and are sent only to the provider you picked, over HTTPS (plain HTTP is allowed only for a model on your own computer). They are never in backups, never synced and never in this repository. Anyone who can use your browser profile can read them, so remove your key on shared computers.
- **Synced progress** on claude.ai is stored under each person's private user area, which no one else can read, not even the app owner.
- No referrer is sent when you follow links out of the app.

## Credits

Step screenshots in `img/` come from Microsoft Learn documentation, © Microsoft Corporation: images from [MicrosoftDocs/azure-docs](https://github.com/MicrosoftDocs/azure-docs), [MicrosoftDocs/azure-compute-docs](https://github.com/MicrosoftDocs/azure-compute-docs), [MicrosoftDocs/azure-monitor-docs](https://github.com/MicrosoftDocs/azure-monitor-docs) and [MicrosoftDocs/sql-docs](https://github.com/MicrosoftDocs/sql-docs) are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); images from [MicrosoftDocs/entra-docs](https://github.com/MicrosoftDocs/entra-docs) are licensed under the MIT License. They were resized and converted to WebP. This project is not affiliated with or endorsed by Microsoft.

## Author

**Ali Hajipour**: [GitHub](https://github.com/Ali-Hajipour) · [LinkedIn](https://www.linkedin.com/in/alihajipour-it)
