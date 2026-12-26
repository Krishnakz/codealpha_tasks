"""Detection records and export utilities (no computer-vision dependency)."""
import csv
import io
from collections import Counter
from dataclasses import dataclass

@dataclass(frozen=True)
class Detection:
    frame: int
    label: str
    confidence: float
    track_id: int | None
    x1: int
    y1: int
    x2: int
    y2: int

def from_result(result, frame: int) -> list[Detection]:
    """Convert an Ultralytics result into serializable records."""
    boxes = result.boxes
    if boxes is None or len(boxes) == 0:
        return []
    ids = boxes.id.cpu().tolist() if boxes.id is not None else [None] * len(boxes)
    return [
        Detection(frame, str(result.names[int(cls)]), round(float(conf), 4),
                  int(tid) if tid is not None else None, *map(round, coords))
        for coords, cls, conf, tid in zip(
            boxes.xyxy.cpu().tolist(), boxes.cls.cpu().tolist(),
            boxes.conf.cpu().tolist(), ids
        )
    ]

def summarize(records):
    """Count observations per class and unique tracked objects."""
    return {
        "observations": len(records),
        "classes": dict(Counter(d.label for d in records)),
        "unique_tracks": len({d.track_id for d in records if d.track_id is not None}),
    }

def csv_report(records):
    buffer = io.StringIO()
    fields = list(Detection.__dataclass_fields__)
    writer = csv.DictWriter(buffer, fieldnames=fields)
    writer.writeheader()
    for row in records:
        writer.writerow(vars(row))
    return buffer.getvalue().encode("utf-8")
