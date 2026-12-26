# CodeAlpha — Artificial Intelligence Internship Practice Projects

December 2026 batch · Suresh Krishna (@Krishnakz)

This repository consolidates four separate, original **AI-assisted practice implementations** into a single reviewable submission collection. Each project has independent source code, setup instructions, requirements, and automated core tests.

| Project | Scope | Details |
|---|---|---|
| [LinguaBridge](./LinguaBridge/) | Language Translation Tool | Multilingual text translation, language detection and pronunciation through external service adapters. |
| [CampusFAQ](./CampusFAQ/) | Chatbot for FAQs | TF-IDF retrieval from an editable FAQ knowledge base, with fallback for low-confidence queries. |
| [MelodyLab](./MelodyLab/) | Original AI Music Generation | Second-order Markov sequence generation using a synthetic scale-degree corpus; WAV and MIDI export. |
| [VisionTrack](./VisionTrack/) | Object Detection and Tracking | Pre-trained YOLOv8, OpenCV and ByteTrack with image/video processing and CSV output. |

## Running a project

Choose a project folder, create and activate a Python virtual environment, install its dependencies, and run `streamlit run app.py`. See each project's README for precise setup instructions and external dependencies.

## Testing and limitations

Run `python -m unittest -v test_core` from the selected project's folder. The four core test suites were run on 26 December 2026; all 12 tests passed. These tests cover core retrieval, generation, validation, provider adapters and export/report logic. Internet-dependent translation and text-to-speech, YOLO model downloads and full Streamlit UI inference require separate local/internet testing as described in the project READMEs. This collection does not claim independently trained neural network models or verified benchmark accuracy.

The code uses only public project material. No personal data, API keys, proprietary recordings or model weights are included.
