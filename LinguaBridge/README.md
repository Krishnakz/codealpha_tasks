# LinguaBridge — Language Translation & Pronunciation

An original CodeAlpha AI internship practice project with a two-panel translation workspace, automatic source detection, multilingual text export and speech pronunciation. Uses an external translation service through deep-translator and gTTS for pronunciation; it does not train a translation model locally.

## Features
- 13 languages, including English, Tamil, Hindi, Malayalam and Telugu.
- Source detection, input validation and a 2,000-character limit.
- Unicode text download and pronunciation MP3 download.
- User consent before network requests; clear errors for unavailable providers.

## Run locally
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Python 3.10+ recommended. No API key is required by these adapters, but internet and provider availability are required. External services may rate-limit or change; review their terms before deploying. Do not send private or confidential text.

## Test
```
python -m unittest -v test_core
```
The unit suite validates input and uses a mocked provider (no real network requests). Manually translate a short phrase and generate its pronunciation when running locally with internet.

## Files
`app.py` interface · `core.py` validation and provider adapters · `test_core.py` unit checks.
