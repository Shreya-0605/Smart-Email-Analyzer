Smart Email Analyzer
=====================

This project provides a simple end-to-end pipeline for:

- Training an email spam/ham classifier.
- Analyzing tone (Formal/Informal/Neutral).
- Detecting urgency (High/Medium/Low).
- Suggesting reply style based on the analysis.
- Exposing the analyzer via a Flask JSON API.

## Requirements

- Python 3.9+
- pip

## Installation

From the `Smart_Email_Analyzer` directory, install dependencies:

```bash
pip install -r requirements.txt
```

Alternatively, you can install packages directly:

```bash
pip install pandas numpy scikit-learn nltk flask
```

## Project Structure

- `dataset/email_data.csv` – Sample training data for spam/ham classification.
- `models/` – Stores the trained model and TF-IDF vectorizer.
- `train_category_model.py` – Script to train and save the classifier and vectorizer.
- `tone_analysis.py` – Tone detection logic.
- `urgency_detection.py` – Urgency detection logic.
- `reply_style.py` – Reply style suggestion logic.
- `analyzer.py` – Main analysis logic combining all components.
- `app.py` – Flask API exposing the `/analyze` endpoint.

## Usage

1. Train the spam/ham classifier (this will create model files in `models/`):

```bash
python train_category_model.py
```

2. Run the Flask API:

```bash
python app.py
```

3. Send a POST request to the API:

```bash
curl -X POST http://127.0.0.1:5000/analyze ^
     -H "Content-Type: application/json" ^
     -d "{\"subject\": \"Meeting tomorrow\", \"message\": \"Hi, can we meet at 10am to discuss the report?\"}"
```

The API will return a JSON response including:

- Category (spam/ham) — will be `unknown` if the spam/ham model has not been trained yet.
- Tone
- Urgency
- Reply style suggestion

