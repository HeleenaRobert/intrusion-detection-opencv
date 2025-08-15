import cv2
from utils.intrusion_utils import apply_intrusion_detection, build_quad_view

# File paths
INPUT_VIDEO = 'input/intruder.mp4'
OUTPUT_ALERT = 'output/video_alert.mp4'
OUTPUT_QUAD = 'output/video_quad.mp4'

# Load video
cap = cv2.VideoCapture(INPUT_VIDEO)
if not cap.isOpened():
    print(f"❌ Unable to open video: {INPUT_VIDEO}")
    exit()

# Get video properties
frame_w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fps = int(cap.get(cv2.CAP_PROP_FPS))
size = (frame_w, frame_h)
quad_size = (2 * frame_w, 2 * frame_h)

# Output writers
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out_alert = cv2.VideoWriter(OUTPUT_ALERT, fourcc, fps, size)
out_quad = cv2.VideoWriter(OUTPUT_QUAD, fourcc, fps, quad_size)

# Initialize background subtractor
bg_sub = cv2.createBackgroundSubtractorKNN(history=200)
frame_count = 0

print("🚨 Intrusion Detection Running... Press 'q' to quit.")

while True:
    ret, frame = cap.read()
    if not ret or frame is None:
        print("✅ Video processing complete.")
        break

    frame_count += 1

    result = apply_intrusion_detection(frame, bg_sub, frame_count)
    if any(r is None for r in result):
         continue


    fg_mask, fg_mask_eroded_color, annotated, eroded_annotated = result

    # Save alert frame and composite
    out_alert.write(eroded_annotated)
    quad_view = build_quad_view(fg_mask, annotated, fg_mask_eroded_color, eroded_annotated)
    out_quad.write(quad_view)

    # Resize for preview display
    preview = cv2.resize(quad_view, None, fx=0.4, fy=0.4)
    cv2.imshow("Intrusion Composite View", preview)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
out_alert.release()
out_quad.release()
cv2.destroyAllWindows()
