from flask import Flask, render_template
from opencv_utils import capture_session
from model_utils import load_model_and_encoder, predict_attention
from flask import send_file, session
from reportlab.pdfgen import canvas
import io

app = Flask(__name__)
app.secret_key = "attention-project-key"

# Load ML model once when server starts
model, label_encoder = load_model_and_encoder()


# Home Page
@app.route("/")
def home():
    return render_template("index.html", title="Home")


# How to Use Page
@app.route("/how-it-works")
def how_it_works():
    return render_template("how_it_works.html", title="How It Works")


# About Project Page
@app.route("/about-project")
def about_project():
    return render_template("about_project.html", title="About Project")


# Analyze Page
@app.route("/analyze", methods=["GET", "POST"])
def analyze():

    # Start webcam session
    result = capture_session(duration=60)

    features = result["features"]
    time_points = result["time_points"]
    attention_history = result["attention_history"]
    session_duration = result["session_duration"]

    # ML Prediction
    prediction = predict_attention(model, label_encoder, features)

    # Attendance logic
    face_presence = features[0]

    if session_duration >= 15 and face_presence >= 25:
        attendance = "Present"
    else:
        attendance = "Absent"

    # Attention score (using face presence)
    attention_score = face_presence

    # Chart statistics
    total_points = len(attention_history)

    attentive_count = sum(1 for x in attention_history if x >= 75)
    distracted_count = total_points - attentive_count

    session["attendance"] = attendance
    session["attention_score"] = attention_score
    session["prediction"] = prediction

    return render_template(
        "result.html",
        prediction=prediction,
        attendance=attendance,
        session_duration=session_duration,
        attention_score=attention_score,
        time_points=time_points,
        attention_history=attention_history,
        attentive_count=attentive_count,
        distracted_count=distracted_count
    )


@app.route("/download-report")
def download_report():

    attendance = session.get("attendance", "N/A")
    attention_score = session.get("attention_score", "N/A")
    prediction = session.get("prediction", "N/A")

    buffer = io.BytesIO()

    p = canvas.Canvas(buffer)

    p.drawString(100, 800, "AI Engagement Analysis Report")

    p.drawString(100, 760, f"Attendance: {attendance}")
    p.drawString(100, 740, f"Attention Score: {attention_score}%")
    p.drawString(100, 720, f"Prediction: {prediction}")

    p.save()

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name="attention_report.pdf",
        mimetype="application/pdf"
    )

if __name__ == "__main__":
    app.run(debug=True)