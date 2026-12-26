# VisionTrack — Object Detection & Tracking

An original CodeAlpha AI internship practice project for analyzing images and short videos. Built with Python, Streamlit, pre-trained YOLOv8, OpenCV and ByteTrack.

## Features
- Image upload and camera snapshot detection with adjustable confidence.
- Video frame analysis with persistent tracking IDs and a configurable frame limit.
- Annotated image/last processed video frame, per-class observation counts and unique track counts.
- Downloadable CSV with frame, class, confidence, tracking ID and bounding box coordinates.

## Run locally
Python 3.10–3.12 recommended. From this directory:
```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
The first analysis downloads YOLOv8 nano weights from Ultralytics. Internet is required for that one-time download; inference runs locally. CPU works, but video processing is slower without a GPU. Only the first selected number of frames is analyzed. No claim of benchmark accuracy is made.

## Verify
```
python -m unittest -v test_core
```
The unit tests check report logic; run an image and a short clip locally to validate model inference. Use only media you have permission to process.

## Project structure
`app.py` — interface and model pipeline; `core.py` — detection records, aggregation and export; `test_core.py` — unit tests.
 
Ultralytics and pretrained weights have their own license terms; this repository includes only original application code, not model weights.
