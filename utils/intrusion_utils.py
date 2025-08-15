import cv2
import numpy as np

# Colors
RED = (0, 0, 255)
YELLOW = (0, 255, 255)
GREEN = (0, 255, 0)

def draw_banner_text(frame, text, banner_height_percent=0.08, font_scale=0.8, text_color=GREEN, font_thickness=2):
    """Draw a black banner on top with centered text."""
    banner_height = int(banner_height_percent * frame.shape[0])
    cv2.rectangle(frame, (0, 0), (frame.shape[1], banner_height), (0, 0, 0), thickness=-1)
    location = (20, int(10 + banner_height / 2))
    cv2.putText(frame, text, location, cv2.FONT_HERSHEY_SIMPLEX, font_scale, text_color, font_thickness, cv2.LINE_AA)


def apply_intrusion_detection(frame, bg_subtractor, frame_count, frame_start=5, ksize=(5, 5), max_contours=3):
    """Process a frame for intrusion detection and return annotated outputs."""
    annotated = frame.copy()
    eroded_annotated = frame.copy()

    fg_mask = bg_subtractor.apply(frame)

    if frame_count <= frame_start:
        return None, None, None, None  # Allow background model to warm up

    # Stage 1: Foreground mask bounding box
    motion_area = cv2.findNonZero(fg_mask)
    if motion_area is not None:
        x, y, w, h = cv2.boundingRect(motion_area)
        cv2.rectangle(annotated, (x, y), (x + w, y + h), RED, thickness=2)
        draw_banner_text(annotated, 'Intrusion Alert', text_color=RED)

    # Stage 2: Eroded mask and bounding
    fg_mask_eroded = cv2.erode(fg_mask, np.ones(ksize, np.uint8))
    motion_eroded = cv2.findNonZero(fg_mask_eroded)
    if motion_eroded is not None:
        xe, ye, we, he = cv2.boundingRect(motion_eroded)
        cv2.rectangle(eroded_annotated, (xe, ye), (xe + we, ye + he), RED, thickness=2)
        draw_banner_text(eroded_annotated, 'Intrusion Alert', text_color=RED)

    # Stage 3: Contours
    contours, _ = cv2.findContours(fg_mask_eroded, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contour_mask_color = cv2.cvtColor(fg_mask_eroded.copy(), cv2.COLOR_GRAY2BGR)

    if contours:
        cv2.drawContours(contour_mask_color, contours, -1, GREEN, thickness=2)
        sorted_contours = sorted(contours, key=cv2.contourArea, reverse=True)

        # Combine top N contour bounding boxes into one
        x1, y1, x2, y2 = None, None, None, None
        for i in range(min(max_contours, len(sorted_contours))):
            xc, yc, wc, hc = cv2.boundingRect(sorted_contours[i])
            if i == 0:
                x1, y1, x2, y2 = xc, yc, xc + wc, yc + hc
            else:
                x1 = min(x1, xc)
                y1 = min(y1, yc)
                x2 = max(x2, xc + wc)
                y2 = max(y2, yc + hc)

        if x1 is not None:
            cv2.rectangle(eroded_annotated, (x1, y1), (x2, y2), YELLOW, thickness=2)
            draw_banner_text(eroded_annotated, 'Intrusion Alert', text_color=RED)

    draw_banner_text(fg_mask, 'Foreground Mask')
    draw_banner_text(contour_mask_color, 'Foreground Mask (Eroded + Contours)')

    return fg_mask, contour_mask_color, annotated, eroded_annotated


def build_quad_view(fg_mask_bgr, annotated, contour_mask_bgr, eroded_annotated):
    """Builds the 2x2 composite view."""
    top = np.hstack([cv2.cvtColor(fg_mask_bgr, cv2.COLOR_GRAY2BGR), annotated])
    bottom = np.hstack([contour_mask_bgr, eroded_annotated])
    quad = np.vstack([top, bottom])

    h, w, _ = quad.shape
    cv2.line(quad, (w // 2, 0), (w // 2, h), YELLOW, thickness=3, lineType=cv2.LINE_AA)
    cv2.line(quad, (0, h // 2), (w, h // 2), YELLOW, thickness=3, lineType=cv2.LINE_AA)

    return quad
