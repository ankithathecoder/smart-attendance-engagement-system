# Smart Attendance & Engagement System

An AI-powered web application that analyzes user attention and engagement during a session using computer vision and machine learning. The system captures webcam input, extracts behavioral features, predicts engagement levels, and generates a visual analysis report.

---

## Features

- Real-time face detection using OpenCV  
- Machine learning based attention prediction  
- Attendance evaluation based on session duration  
- Attention score visualization with charts  
- Attentive vs distracted analysis  
- Dark and light mode interface  
- Downloadable session report  

---

## Technologies Used

- Python  
- Flask  
- OpenCV  
- Scikit-learn  
- NumPy  
- Chart.js  
- Bootstrap  

---

## Machine Learning Model

The engagement prediction model was trained on a generated dataset that simulates user behavior during attention tracking sessions.

**Input Features**
- Face presence percentage  
- Out-of-frame frame count  
- Face movement score  
- Average face size  
- Session duration  

Noise was introduced into the dataset to simulate realistic variations in user behavior.

**Model Used:** Random Forest Classifier  
**Accuracy:** ~86%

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

Clone the repository

```bash
git clone https://github.com/ankithathecoder/smart-attendance-engagement-system.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser and go to

```
http://127.0.0.1:5000
```

---

## Model Files

Trained machine learning model files are not included in this repository.

Place them inside the `models` directory:

```
models/
│
├── attention_model.pkl
└── label_encoder.pkl
```

---

## Limitations

- Face detection accuracy depends on lighting conditions  
- Engagement prediction is based on limited behavioral features  
- The system is intended for demonstration purposes
