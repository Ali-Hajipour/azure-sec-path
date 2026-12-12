# Azure Sec Path

A guided, gamified learning path from Azure fundamentals to the Microsoft **SC-500** labs, built as a single HTML page.

## Features

- **118 lab rooms** in 17 phases (setup, AZ-900, AZ-104, then every SC-500 section). Rooms unlock one at a time, with step-by-step tasks and a final question.
- **Checkpoint exams** every five rooms. You need 70% to continue, and questions you get wrong come back later.
- **Study room** with the five skill areas, spaced-repetition flashcards and timed practice exams.
- **AI tutor** that knows which lab and step you are on.
- **Progress page**: activity calendar, progress by phase, your notes, and backup/restore.
- Search across all rooms, keyboard shortcuts, phone layout and reduced-motion support.

## Running it

Open `index.html` in a browser. Progress is saved in the browser's local storage.

The AI features (tutor, answer checking, exam and flashcard generation) and cloud sync use the Claude artifact runtime, so they only work when the page runs as a Claude artifact on claude.ai. Everything else works offline.

## Author

**Ali Hajipour**: [GitHub](https://github.com/Ali-Hajipour) · [LinkedIn](https://www.linkedin.com/in/alihajipour-it)
