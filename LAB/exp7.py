
import cv2
import numpy as np

width = 640
height = 480

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter("sample_video.mp4", fourcc, 20, (width, height))

for i in range(100):
    frame = np.zeros((height, width, 3), dtype=np.uint8)

    x = 50 + i * 5
    cv2.circle(frame, (x, 240), 40, (0, 255, 0), -1)

    cv2.putText(frame, "Sample Video", (200, 50),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    out.write(frame)

out.release()

print("Sample video created successfully!")

import cv2

path = "sample_video.mp4"

for mode, delay in [("Normal Motion", 50),
                    ("Slow Motion", 150),
                    ("Fast Motion", 10)]:

    cap = cv2.VideoCapture(path)

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow(mode, frame)

        if cv2.waitKey(delay) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

print("Video processing completed!")

