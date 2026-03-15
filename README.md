# Smart Attendance & Engagement System

An AI-powered web application that analyzes user attention and engagement during a session using computer vision and machine learning.
The system captures webcam input, extracts behavioral features, predicts attention levels, and generates an engagement report with visual analytics.

---

## Features

* Real-time face detection using OpenCV
* Attention prediction using a trained Machine Learning model
* Attendance evaluation based on session duration
* Attention score visualization using charts
* Attentive vs distracted analysis
* Interactive dashboard with dark/light mode
* Downloadable session report

---

## Technologies Used

* Python
* Flask
* OpenCV
* Scikit-learn
* NumPy
* Chart.js
* Bootstrap

---

## How the System Works

1. The user navigates to the **Analyze** page and starts a session.
2. The webcam opens and begins capturing frames.
3. The system detects the user's face and extracts behavioral features such as:

   * Face presence
   * Face movement
   * Face size
   * Out-of-frame duration
4. These features are passed to a machine learning model that predicts the user's engagement level.
5. The system generates an analysis report including:

   * Attendance status
   * Attention score
   * Engagement prediction
   * Attention trend over time
   * Attentive vs distracted breakdown

---

## Screenshots

| Home (Dark Mode) | Home (Light Mode) |
|---|---|
| ![Home Dark](screenshots/home_dark_mode.png) | ![Home Light](screenshots/home_light_mode.png) |

| Present – Medium Attention | Present – High Attention |
|---|---|
| ![Medium](screenshots/result_present_medium.png) | ![High](screenshots/result_present_high.png) |

| Low Attention Score | Absent Session |
|---|---|
| ![Low](screenshots/result_present_low.png) | ![Absent](screenshots/result_absent.png) |

---

## Installation

1. Clone the repository

```bash
git clone https://github.com/ankithathecoder/smart-attendance-engagement-system.git
```

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the application

```bash
python app.py
```

4. Open your browser and go to

```
http://127.0.0.1:5000
```

---
## Model Files

The trained machine learning model files are not included in this repository.

To run the project fully, place the trained model files inside the `models/` directory:

models/
├── attention_model.pkl
└── label_encoder.pkl
---

## Limitations

* Face detection accuracy depends on lighting conditions.
* Attention prediction is based on limited behavioral features.
* The system is intended for demonstration and research purposes.

---

## Future Improvements

* Real-time webcam streaming inside the browser
* Improved attention detection models
* Multi-user classroom analytics
* Eye gaze tracking
* Advanced behavioral analytics
