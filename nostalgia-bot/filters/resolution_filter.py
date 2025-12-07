import cv2
import numpy as np

def filter_by_resolution(items):
    out = []
    for item in items:
        try:
            img = cv2.imdecode(np.frombuffer(item["content"], np.uint8), cv2.IMREAD_COLOR)
            if img is None:
                continue
            h, w = img.shape[:2]
            item["width"] = w
            item["height"] = h
            if max(w, h) <= 480:
                out.append(item)
        except:
            continue
    return out
