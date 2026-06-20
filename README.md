# Anagram Puzzle Video Generator

A programmatic, animated video generator for a word puzzle series ("See & Say English"). 
This project uses **HyperFrames** and **GSAP** to orchestrate a 60-second video challenge where viewers must unscramble a 5-letter word ("HEART" -> "EARTH").

## Features
- **Hand-drawn Aesthetic:** Features a cozy notebook theme, using custom fonts (Kalam) and SVGs that draw themselves.
- **Dynamic Animations:** Fully deterministic GSAP timelines powering scene transitions, a countdown timer, and kinetic typography.
- **Procedural Sound Effects:** Synchronized SFX generation (whooshes, pops, chimes, ticks, shuffles) via Python.

## Prerequisites
- Node.js (v18+)
- Python 3 (for SFX generation)

## Quick Start

1. **Generate Sound Effects:**
   ```bash
   python3 generate_sfx.py
   ```

2. **Preview the Video:**
   ```bash
   npm run dev
   ```
   *Note: This starts a background preview server. Keep it running while editing.*

3. **Lint & Check:**
   ```bash
   npm run check
   ```

4. **Render to MP4:**
   ```bash
   npm run render
   ```

## Architecture
- `index.html`: The root timeline and layout.
- `compositions/puzzle.html`: The core sub-composition containing all scenes and GSAP animation logic.
- `generate_sfx.py`: The procedural audio generator script.
- `assets/`: Media files including fonts, voiceovers, and generated sound effects.
