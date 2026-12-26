# MelodyLab — Original AI Music Sequence Generator

A CodeAlpha AI internship practice project exploring statistical sequence generation. MelodyLab learns second-order transition probabilities from a synthetic scale-degree corpus and samples new, controllable note sequences. It is not an LSTM or a trained commercial music model.

## Features
- Three musical scales, 2–16 bars, tempo, creativity and deterministic seed controls.
- Trainable second-order Markov model with temperature-adjusted transition weights.
- Pitch contour visualization, local WAV oscillator preview and standard MIDI export.
- Four General MIDI instrument choices for DAW playback.

All training sequences are generated from original synthetic scale-degree rules; no copyrighted recordings or MIDI files are included. The preview intentionally uses a simple oscillator, not a sampled instrument.

## Start
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Python 3.10+ recommended. The core generator requires only the Python standard library; no model downloads or API keys.

## Tests
```
python -m unittest -v test_core
```
The checks cover deterministic generation, scale/rhythm, MIDI header and WAV duration. Open an exported MIDI in your DAW to choose real instruments and arrange it.

## Files
`core.py` model, generation and exports · `app.py` interactive UI · `test_core.py` unit tests.
