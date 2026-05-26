# smart-interview-monitoring-system
Smart Interview Monitoring System 

AI-based smart interview proctoring system developed using Python, OpenCV, Tkinter, and automation concepts.
This project is designed to monitor candidates during online interviews and detect suspicious activities in real-time using webcam-based face detection and behavioral tracking.

Features Included

✅ Real-Time Face Detection
Detects candidate face using OpenCV Haar Cascade.
Displays live monitoring through webcam.

✅ Candidate Status Detection
System automatically shows:

CANDIDATE OK
LOOKING AWAY
NO FACE DETECTED
CHEATING ALERT

based on candidate behavior.

✅ Looking Away Detection
Detects if candidate is continuously looking away from screen.
Triggers suspicious activity alert after a few seconds.

✅ Multiple Face Detection
Detects more than one face in camera frame.
Useful for preventing external assistance during interviews.

✅ Suspicious Activity Counter
Counts suspicious activities in real-time.
Displays total count in dashboard.

✅ Screenshot Capture System
Automatically captures screenshots when:

Multiple faces detected
Suspicious activity detected

Used as evidence logging system.

✅ Sound Alert System
Beep alert triggered during suspicious behavior.
Immediate warning mechanism for monitoring.

✅ Live Dashboard Monitoring
Tkinter-based dashboard displaying:

Current candidate status
Live time
Suspicious activity count

✅ Activity Logging
Stores suspicious events inside:
activity_log.txt
with timestamps for future review.

🛠️ Technologies Used
Python
OpenCV
Tkinter
Winsound
Automation Concepts

🔥 Future Enhancements
Planned advanced features:

Phone Detection
Eye Tracking
Head Pose Estimation
AI Behavior Scoring
Tab Switching Detection
Cloud Database Integration
