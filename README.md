# PRODIGY_ML_04 - Hand Gesture Recognition System

## Overview

This project is a real-time Hand Gesture Recognition System developed as part of the Machine Learning Internship at ProDigy Infotech.

The system uses Deep Learning, Convolutional Neural Networks (CNN), TensorFlow, and OpenCV to recognize different hand gestures from webcam input.

---

## Features

- Real-time hand gesture recognition
- CNN-based deep learning model
- Webcam integration using OpenCV
- Gesture prediction display
- High accuracy model

---

## Technologies Used

- Python
- TensorFlow / Keras
- OpenCV
- NumPy
- Matplotlib
- Scikit-learn

---

## Dataset

Dataset used:
LeapGestRecog Dataset from Kaggle

The dataset contains multiple hand gesture images for training and testing the model.

---

## Project Structure

```text
PRODIGY_ML_04/

├── app/
│   └── app.py

├── dataset/

├── model/
│   └── gesture_model.keras

├── notebook/
│   └── hand_gesture_recognition.ipynb

├── screenshots/
│   ├── training_accuracy.png
│   └── webcam_prediction.png

├── README.md

├── requirements.txt
```

---

## Model Training

The CNN model was trained using:
- Image preprocessing
- Normalization
- Label encoding
- Train-test split
- Convolutional Neural Networks

The model achieved very high validation accuracy during training.

---

## Screenshots

### Training Accuracy

![Training Accuracy](screenshots/training_accuracy.png)

---

### Webcam Prediction

![Webcam Prediction](screenshots/webcam_prediction.png)

---

## How to Run the Project

### 1. Clone Repository

```bash
git clone https://github.com/Nithya200505/PRODIGY_ML_04.git
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Run Application

```bash
cd app
python app.py
```

---

## Output

- Webcam opens successfully
- Hand gestures are detected in real-time
- Predicted gesture name is displayed on screen

---

## Internship Task

Task-04:
Develop a hand gesture recognition model that can accurately identify and classify different hand gestures from image or video data.

---

## Author

Nithya Sri  
Machine Learning Intern at ProDigy Infotech