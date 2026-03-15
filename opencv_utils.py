import cv2
import numpy as np
import time

# Load face detection model
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


def capture_session(duration=60):
    """
    Captures webcam frames and extracts engagement features.

    Returns:
        dict containing:
        - features (for ML model)
        - time_points (for charts)
        - attention_history (for charts)
        - session_duration
    """

    cap = cv2.VideoCapture(0)

    start_time = time.time()

    total_frames = 0
    face_detected_frames = 0
    out_of_frame_count = 0

    face_sizes = []
    movement_scores = []

    prev_center = None

    # For chart tracking
    time_points = []
    attention_history = []

    checkpoint_interval = 5
    next_checkpoint = checkpoint_interval

    while True:

        ret, frame = cap.read()
        if not ret:
            break

        total_frames += 1

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        faces = face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5
        )

        if len(faces) > 0:

            face_detected_frames += 1

            # choose largest detected face
            x, y, w, h = max(faces, key=lambda f: f[2] * f[3])

            face_sizes.append(w * h)

            center = (x + w // 2, y + h // 2)

            if prev_center is not None:
                movement = np.linalg.norm(
                    np.array(center) - np.array(prev_center)
                )
                movement_scores.append(movement)

            prev_center = center

            # draw rectangle
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        else:
            out_of_frame_count += 1

        cv2.imshow("Attention Tracking", frame)

        elapsed_time = time.time() - start_time

        # Save timeline data every few seconds
        if elapsed_time >= next_checkpoint:

            current_presence = (
                (face_detected_frames / total_frames) * 100
                if total_frames > 0 else 0
            )

            time_points.append(int(elapsed_time))
            attention_history.append(float(current_presence))

            next_checkpoint += checkpoint_interval

        # ESC key stops recording early
        if cv2.waitKey(1) & 0xFF == 27:
            break

        # Stop after session duration
        if elapsed_time > duration:
            break

    cap.release()
    cv2.destroyAllWindows()

    session_duration_sec = int(time.time() - start_time)

    face_presence_pct = (
        (face_detected_frames / total_frames) * 100
        if total_frames > 0 else 0
    )

    avg_face_size = np.mean(face_sizes) if face_sizes else 0
    movement_score = np.mean(movement_scores) if movement_scores else 0

    features = [
        float(face_presence_pct),
        int(out_of_frame_count),
        float(movement_score),
        float(avg_face_size),
        int(session_duration_sec)
    ]

    return {
        "features": features,
        "time_points": time_points,
        "attention_history": attention_history,
        "session_duration": session_duration_sec
    }