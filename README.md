# Math Quest: The Lost Kingdom

A gamified math learning app for Grade 7 students. Built as a single-page web game with story-driven progression across four math worlds.

**Play it:** https://amitauti.github.io/math-quest/

**Status:** playable prototype. The hosted version runs without the backend, so progress is not saved between visits.

## Worlds & Topics

| World | Topic | Levels |
|---|---|---|
| Fraction Forest | Fractions & decimals | Simplifying, Adding/Subtracting, Multiply/Divide & Decimals |
| Algebra Archipelago | Pre-algebra | Variables & expressions, One-step equations, Two-step equations |
| Ratio Realm | Ratios & proportions | Basic ratios, Proportions, Percentages |
| Geometry Citadel | Geometry basics | Angles, Area & perimeter, Volume |

## Features

- **12 levels** with 100+ curriculum-aligned questions
- **Progressive unlocking** — complete all 3 levels in a world to unlock the next
- **Star system** — earn stars by getting 4/5 correct on each level
- **Study Guide** — if a student struggles (2+ failures on a level), a 📖 tutorial appears with:
  - **Understand** — concept explanation with visual diagrams
  - **See It Solved** — step-by-step worked examples
  - **Try It** — free-text practice problems with hints and feedback
- **Progress persistence** — stars and struggle tracking saved via backend API
- **Sound effects** — procedural Web Audio API (correct, wrong, level complete, confetti)
- **iPad optimized** — touch-friendly, Add to Home Screen support

## Tech Stack

- **Frontend:** Single HTML file with inline CSS/JS
- **Backend:** FastAPI + SQLite (`api_server.py`) for progress persistence
- **Fonts:** Chillax (display) + Plus Jakarta Sans (body) via CDN
- **No build step** — just serve the files

## Running Locally

### Frontend only (no progress saving)

```bash
git clone https://github.com/amitauti/math-quest.git
cd math-quest
npx serve . -l 3000
```

### With progress persistence

```bash
pip install fastapi uvicorn
python api_server.py
# Serves API on port 8000
# Then serve frontend on port 3000
npx serve . -l 3000
```

The frontend looks for the backend at `localhost:8000`. If it is not running, the game plays normally in offline mode.

## Deployment

GitHub Pages publishes the `main` branch root to https://amitauti.github.io/math-quest/.

## License

[MIT](LICENSE)
