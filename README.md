# Tone Generator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Synthesise WAV tones and chords with pure Python: four waveforms, single notes or frequencies, and full major/minor chords with smooth fades.

## Features

- Sine, square, sawtooth and triangle waveforms
- Generate by frequency, note name (A4) or chord (C:major)
- Fade in/out so tones start and end cleanly
- Pure stdlib wave + math synthesis

## How to Run

```bash
python3 tone_generator.py --note A4 --wave sine --duration 1 --output tone.wav
```

## Example Output

```
Generated note A4 (440.00 Hz) as sine wave, 1s -> tone.wav
```

## Author

**Shabd Vyas** — Junior AI Engineer
