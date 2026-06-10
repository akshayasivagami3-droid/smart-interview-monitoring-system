import os
from reportlab.pdfgen import canvas
from time import time
from flask import Flask, render_template, redirect,send_file, send_from_directory,request
import subprocess

app = Flask(__name__)

candidate_name = "Not Set"
theme = "light"
session_start_time = "Not Started"
session_end_time = "Not Finished"
status = "SYSTEM READY"
suspicious_count = 0

@app.route("/")
def home():
    try:
        with open("data.txt", "r") as f:
            current_status = f.read()
    except:
        current_status = "SYSTEM READY"  
    print("STATUS READ:", current_status)

    try:
        with open("count.txt", "r") as f:
            suspicious_count = int(f.read())
    except:
        suspicious_count = 0

    import os
    print("LOG FILE:", os.path.abspath("activity_log.txt"))
    try:
        with open("activity_log.txt", "r") as f:
            logs = f.readlines()[-10:]
    except:
        logs = []

    try:
        with open("history.txt", "r") as f:
            history = f.readlines()[-10:]
    except:
        history = []

    images = []
    for file in os.listdir("."):
        if file.endswith(".jpg"):
            images.append(file)
    images = sorted(images, reverse=True)[:10]
    return render_template("index.html", status=current_status,
                            suspicious_count=suspicious_count,
                            logs=logs,
                            images=images,
                            history=history,
                            candidate_name=candidate_name,
                            theme=theme)


@app.route("/set_name", methods=["POST"])
def set_name():
    global candidate_name

    candidate_name = request.form["candidate_name"]

    return redirect("/")


@app.route("/darkmode")
def darkmode():

    global theme

    if theme == "light":
        theme = "dark"
    else:
        theme = "light"

    return redirect("/")


@app.route('/images/<filename>')
def serve_image(filename):
    return send_from_directory('.', filename)


@app.route("/start")
def start_monitoring():
    import subprocess
    import sys
    global current_status
    current_status = "MONITORING STARTED"
    import time
    global session_start_time
    session_start_time = time.strftime("%H:%M:%S")
    with open("data.txt", "w") as f:
        f.write("MONITORING STARTED")
    subprocess.Popen([sys.executable, "main.py"],creationflags=subprocess.CREATE_NEW_CONSOLE)
    print("Trying to start main.py")
    from flask import redirect
    return redirect("/")


@app.route("/status")
def get_status():
    try:
        with open("data.txt", "r") as f:
            return f.read()
    except:
        return "No data available"
    

@app.route("/stop")
def stop_monitoring():
    global current_status
    global suspicious_count
    global session_end_time

    import time
    
    session_end_time = time.strftime("%H:%M:%S")
    try:
        with open("count.txt", "r") as f:
            suspicious_count = int(f.read())
    except:
        suspicious_count = 0
    with open("history.txt", "a") as f:
        f.write(
        f"{candidate_name} | "
        f"{session_start_time} | "
        f"{session_end_time} | "
        f"Suspicious: {suspicious_count}\n"
    )

    
    current_status = "SYSTEM READY"
    suspicious_count = 0

    with open("data.txt", "w") as f:
        f.write("SYSTEM READY")
    with open("count.txt", "w") as f:
        f.write("0")

    return redirect("/")


@app.route("/report")
def report():

    try:
        with open("count.txt", "r") as f:
            suspicious_count = int(f.read())
    except:
        suspicious_count = 0

    try:
        with open("activity_log.txt", "r") as f:
            logs = f.readlines()
    except:
        logs = []

    import os

    screenshot_count = 0

    for file in os.listdir("."):
        if file.endswith(".jpg"):
            screenshot_count += 1

    return render_template(
        "report.html",
        suspicious_count=suspicious_count,
        security_score=max(0, 100 - (suspicious_count * 5)),
        total_logs=len(logs),
        screenshot_count=screenshot_count,
        candidate_name=candidate_name,
session_start_time=session_start_time,
session_end_time=session_end_time
    )
@app.route("/download_report")
def download_report():
    try:
        with open("count.txt", "r") as f:
            suspicious_count = int(f.read())
    except:
        suspicious_count = 0

    pdf = canvas.Canvas("report.pdf")

    pdf.drawString(100, 800, "SMART INTERVIEW MONITORING REPORT")

    pdf.drawString(
        100, 760,
        f"Candidate Name: {candidate_name}"
    )

    pdf.drawString(
        100, 730,
        f"Suspicious Count: {suspicious_count}"
    )

    score = max(0, 100 - (suspicious_count * 5))

    pdf.drawString(
        100, 700,
        f"Security Score: {score}/100"
    )

    pdf.drawString(
        100, 670,
        f"Session Start: {session_start_time}"
    )

    pdf.drawString(
        100, 640,
        f"Session End: {session_end_time}"
    )

    pdf.save()

    return send_file(
        "report.pdf",
        as_attachment=True
    )

@app.route("/clear_logs")
def clear_logs():

    open("activity_log.txt", "w").close()

    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)