# CampusFAQ — Grounded FAQ Chatbot

An original CodeAlpha AI internship practice project for campus-information retrieval. It ranks a curated FAQ knowledge base by word and character n-gram TF-IDF cosine similarity, then responds from the matched source rather than inventing an answer.

## Features
- Chat interface with confidence threshold, matched source question and suggestions.
- Ten built-in generic demonstration FAQs; replace them with information approved by your institution.
- Custom JSON knowledge base upload with validation and size limit.
- Low-confidence fallback instead of a hallucinated answer. Similarity scores are not calibrated probabilities.

## Quick start
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
Use Python 3.10+. Inference is local; no API key or online LLM is required.

## Try it
Ask "library membership", "exam result" or "portal password". An unrelated question should trigger a fallback.

## Customize
Each item in `knowledge.json` uses an `id`, `question`, optional `aliases` list and `answer`. Use verified public information only. Do not include personal records or credentials. This application is not an official college service.

## Test
```
python -m unittest -v test_core
```
`core.py` retrieval and validation · `app.py` UI · `knowledge.json` sample FAQs.
