# Azure Sec Path

A guided, gamified learning path from Azure fundamentals to the Microsoft **SC-500** labs, built as a single HTML page.

## Features

- **118 lab rooms** in 17 phases (setup, AZ-900, AZ-104, then every SC-500 section). Rooms unlock one at a time, with step-by-step tasks and a final question.
- **Checkpoint exams** every five rooms. You need 70% to continue, and questions you get wrong come back later.
- **Study room** with the five skill areas, spaced-repetition flashcards and timed practice exams.
- **AI tutor** that knows which lab and step you are on.
- **Progress page**: activity calendar, progress by phase, your notes, and backup/restore.
- Search across all rooms, keyboard shortcuts, phone layout and reduced-motion support.


## Profiles and progress memory

- On first visit the app asks for a name (and an optional short bio) and creates a profile.
- Each profile keeps its own progress, notes, flashcards and exam results. Several people can share one device: switch or add profiles from the profile button in the header.
- Progress is saved automatically in the browser (localStorage). When the app runs on claude.ai it is also synced to the viewer's own Claude account.
- Progress → Backup lets you copy your progress and restore it on another device.

## AI tutor: bring your own AI

The tutor, lab answer checking, checkpoint exams and practice exams use the **visitor's own** AI, never the author's.

- **On claude.ai:** the app uses the Claude account of whoever opens it.
- **Running from this repo or a local file:** open Settings → AI tutor, pick a provider and paste your own API key:
  Claude (Anthropic API), ChatGPT (OpenAI API), Gemini (Google AI Studio), OpenRouter, Ollama (local, no key), or any OpenAI-compatible endpoint.
- The key is stored only in your browser (`localStorage`) and sent only to the provider you chose. It is never saved in your progress, never synced, and never committed to this repository.
- For Claude Opus 5.5 and Sonnet 5.5 the app turns on Anthropic's server-side fallbacks, so a refused request is retried on a fallback model.
- With Ollama, start it with `OLLAMA_ORIGINS` set so the browser page is allowed to call it.

## Running it

Open `index.html` in a browser. Progress is saved in the browser's local storage.

The AI features (tutor, answer checking, exam and flashcard generation) and cloud sync use the Claude artifact runtime, so they only work when the page runs as a Claude artifact on claude.ai. Everything else works offline.

## Author

**Ali Hajipour**: [GitHub](https://github.com/Ali-Hajipour) · [LinkedIn](https://www.linkedin.com/in/alihajipour-it)
