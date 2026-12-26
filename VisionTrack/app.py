"""VisionTrack: image detection and bounded video tracking."""
from pathlib import Path
import tempfile
import cv2
import numpy as np
from PIL import Image
import streamlit as st
from ultralytics import YOLO
from core import from_result, summarize, csv_report

st.set_page_config(page_title="VisionTrack", page_icon="📷", layout="wide")
st.title("VisionTrack")
st.caption("Computer vision workspace · object detection and tracking")
st.sidebar.header("Analysis settings")
confidence = st.sidebar.slider("Minimum confidence", .10, .95, .45, .05)
mode = st.sidebar.radio("Media", ["Image", "Video", "Camera snapshot"])
limit = st.sidebar.slider("Video frame limit", 30, 600, 180, 30)
st.sidebar.info("YOLO weights download on first run. Media stays on this app's host; do not upload sensitive footage to a shared deployment.")

def show_report(rows):
    stats = summarize(rows)
    a,b,c = st.columns(3)
    a.metric("Observations", stats["observations"])
    b.metric("Classes", len(stats["classes"]))
    c.metric("Unique track IDs", stats["unique_tracks"])
    if stats["classes"]:
        st.bar_chart({"Object class":list(stats["classes"]), "Observations":list(stats["classes"].values())}, x="Object class", y="Observations")
    st.download_button("Download detection CSV", csv_report(rows), "detections.csv", "text/csv")

if mode == "Camera snapshot":
    uploaded = st.camera_input("Take a photograph")
else:
    uploaded = st.file_uploader("Choose media", type=["png","jpg","jpeg","webp"] if mode == "Image" else ["mp4","mov","avi"])
if not uploaded:
    st.info("Choose an image, a short clip, or take a camera snapshot.")
elif uploaded.size > 80_000_000:
    st.error("File exceeds the 80 MB limit.")
elif st.button("Run analysis", type="primary"):
    try:
        with st.spinner("Loading detector..."):
            model = YOLO("yolov8n.pt")
        if mode != "Video":
            img = Image.open(uploaded)
            if img.width * img.height > 30_000_000:
                raise ValueError("Image is too large; resize it first.")
            frame = cv2.cvtColor(np.asarray(img.convert("RGB")), cv2.COLOR_RGB2BGR)
            result = model.predict(frame, conf=confidence, verbose=False)[0]
            left,right = st.columns(2)
            left.image(img, caption="Original", use_container_width=True)
            right.image(result.plot(), channels="BGR", caption="Detected objects", use_container_width=True)
            show_report(from_result(result, 0))
        else:
            rows=[]
            view = st.empty()
            progress = st.progress(0)
            with tempfile.TemporaryDirectory() as tmp:
                suffix = Path(uploaded.name).suffix.lower()
                source = Path(tmp) / ("input" + suffix)
                source.write_bytes(uploaded.getvalue())
                cap = cv2.VideoCapture(str(source))
                try:
                    if not cap.isOpened():
                        raise ValueError("Video cannot be decoded.")
                    count = 0
                    while count < limit:
                        ok, frame = cap.read()
                        if not ok:
                            break
                        count += 1
                        result = model.track(frame, persist=True, tracker="bytetrack.yaml",
                                             conf=confidence, verbose=False)[0]
                        rows.extend(from_result(result, count))
                        if count == 1 or count % 5 == 0:
                            view.image(result.plot(), channels="BGR",
                                       caption=f"Frame {count}", use_container_width=True)
                        progress.progress(count / limit)
                    if not count:
                        raise ValueError("No readable frames.")
                    view.image(result.plot(), channels="BGR", caption=f"Final analyzed frame {count}")
                    progress.progress(1.0)
                    st.success(f"Processed {count} frames. Analysis capped at {limit}.")
                finally:
                    cap.release()
            show_report(rows)
    except Exception as exc:
        st.error(f"Analysis could not finish: {exc}")
