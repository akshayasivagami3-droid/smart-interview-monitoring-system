import cv2
print("MAIN.PY STARTED")
import time
import winsound
import tkinter as tk

# -----------------------------
# CREATE DASHBOARD WINDOW
# -----------------------------

root = tk.Tk()
root.title("Interview Monitoring Dashboard")
root.geometry("500x300")

status_label = tk.Label(
    root,
    text="SYSTEM STARTING...",
    font=("Arial", 20),
    fg="blue"
)

status_label.pack()
time_label = tk.Label(
    root,
    text="Time",
    font=("Arial", 14),
    fg="black"
)
time_label.pack()
suspicious_label = tk.Label(
    root,
    text="Suspicious Activity: 0",
    font=("Arial", 14),
    fg="red"
)

suspicious_label.pack()

# -----------------------------
# LOAD FACE DETECTOR
# -----------------------------
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    'haarcascade_frontalface_default.xml'
)

# -----------------------------
# OPEN CAMERA
# -----------------------------
cap = cv2.VideoCapture(0)
print("Camera object created")
if not cap.isOpened():
    print("Camera NOT OPENED")

# -----------------------------
# VARIABLES
# -----------------------------
away_start = None
last_screenshot_time = 0
suspicious_count = 0
alert_given = False
# -----------------------------
# CREATE LOG FILE
# -----------------------------
log_file = open("activity_log.txt", "a")
print("LOG FILE OPENED")
while True:

    ret, frame = cap.read()

    if not ret:
        break

    # -----------------------------
    # CONVERT FRAME TO GRAY
    # -----------------------------
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # -----------------------------
    # DETECT FACES
    # -----------------------------
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    # -----------------------------
    # DEFAULT STATUS
    # -----------------------------
    text = "NO FACE DETECTED"
    color = (0, 0, 255)

    # -----------------------------
    # NO FACE DETECTED
    # -----------------------------
    if len(faces) == 0:

        text = "NO FACE DETECTED"
        with open("data.txt", "w") as f:
            f.write(text)
        color = (0, 0, 255)

    # -----------------------------
    # MULTIPLE FACE DETECTED
    # -----------------------------
    elif len(faces) > 1:

        text = "CHEATING ALERT: MULTIPLE FACES"
        with open("data.txt", "w") as f:
            f.write(text)
        color = (0, 0, 255)

        # SOUND ALERT
        winsound.Beep(1000, 500)

        current_time = time.time()

        # SAVE SCREENSHOT
        if current_time - last_screenshot_time > 5:

            filename = f"multiple_faces_{int(current_time)}.jpg"

            cv2.imwrite(filename, frame)

            # SAVE LOG
            log_time = time.strftime("%H:%M:%S")

            log_file.write(
                f"{log_time} - Multiple Faces Detected\n"
            )

            last_screenshot_time = current_time

        away_start = None

    # -----------------------------
    # SINGLE FACE DETECTED
    # -----------------------------
    elif len(faces) == 1:

        for (x, y, w, h) in faces:

            # DRAW RECTANGLE
            cv2.rectangle(
                frame,
                (x, y),
                (x + w, y + h),
                (255, 0, 0),
                2
            )

            # FACE CENTER
            face_center_x = x + w // 2

            # -----------------------------
            # LOOKING AWAY DETECTION
            # -----------------------------
            if face_center_x < 220 or face_center_x > 420:

                if away_start is None:
                    away_start = time.time()

                elapsed = time.time() - away_start

                # -----------------------------
                # SUSPICIOUS ACTIVITY
                # -----------------------------
                if elapsed > 5:

                    text = "SUSPICIOUS ACTIVITY DETECTED"
                    if not alert_given:
                          suspicious_count += 1
                          print("SUSPICIOUS COUNT =", suspicious_count)
                          alert_given = True
                          with open("count.txt", "w") as f:
                              f.write(str(suspicious_count))
                    color = (0, 0, 255)
                    with open("data.txt", "w") as f:
                        f.write(text)
                    # SOUND ALERT
                    winsound.Beep(1500, 700)

                    current_time = time.time()

                    # SAVE SCREENSHOT
                    if current_time - last_screenshot_time > 5:

                        filename = (
                            f"suspicious_{int(current_time)}.jpg"
                        )

                        cv2.imwrite(filename, frame)

                        # SAVE LOG
                        log_time = time.strftime("%H:%M:%S")

                        log_file.write(
                            f"{log_time} - Looking Away Detected\n"
                        )
                        log_file.flush()
                        print("LOG WRITTEN")

                        last_screenshot_time = current_time

                else:

                    text = "LOOKING AWAY"
                    with open("data.txt", "w") as f:
                        f.write(text)
                    color = (0, 255, 255)

            else:

                away_start = None
                alert_given = False

                text = "CANDIDATE OK"
                with open("data.txt", "w") as f:
                    f.write(text)
                color = (0, 255, 0)

    # -----------------------------
    # UPDATE DASHBOARD
    # -----------------------------
    try:
        status_label.config(text=text)
        suspicious_label.config(
            text=f"Suspicious Activity: {suspicious_count}"
        )
        time_label.config(
            text="Time: " + time.strftime("%H:%M:%S")
        )
        if "OK" in text:
            status_label.config(fg="green")
        elif "LOOKING" in text:
            status_label.config(fg="orange")
        else:
            status_label.config(fg="red")
        root.update_idletasks()
        root.update()
    except:
        break
    

    # -----------------------------
    # DISPLAY STATUS ON CAMERA
    # -----------------------------
    cv2.putText(
        frame,
        text,
        (40, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        color,
        3
    )

    # -----------------------------
    # SHOW CAMERA WINDOW
    # -----------------------------
    cv2.imshow(
        "Smart Interview Monitoring System",
        frame
    )

    # -----------------------------
    # PRESS Q TO EXIT
    # -----------------------------
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -----------------------------
# RELEASE CAMERA
# -----------------------------
with open("data.txt", "w") as f:
    f.write("MONITORING STOPPED")
with open("count.txt", "w") as f:
    f.write("0")
    
cap.release()

# CLOSE WINDOWS
cv2.destroyAllWindows()

# CLOSE LOG FILE
log_file.close()