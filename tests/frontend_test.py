from flask import Flask, render_template

app = Flask(__name__)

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
    return render_template("analyze.html", title="Analyze")


# Result Page (dummy result for now)
@app.route("/result")
def result():
    dummy_prediction = "High Attention"
    dummy_features = [95, 2, 3.5, 45000, 10]

    return render_template(
        "result.html",
        title="Result",
        prediction=dummy_prediction,
        features=dummy_features
    )


# Dummy PDF download route
@app.route("/download-report")
def download_report():
    return "PDF download feature will be added later."


if __name__ == "__main__":
    app.run(debug=True)