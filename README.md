# Traffic Classification System Using Machine Learning

## 📌 Abstract

The rapid growth of network usage has increased the need for efficient traffic monitoring and classification systems. This project presents a machine learning-based approach to classify network traffic using packet-level data. By analyzing features extracted from captured packets, the system can identify different types of traffic and detect abnormal patterns. A web-based interface is developed using Flask to make the system interactive and easy to use.

---

## 📌 Problem Statement

Traditional network monitoring systems rely heavily on manual analysis or rule-based detection, which is inefficient and not scalable. There is a need for an automated system that can:

* Analyze large volumes of network traffic
* Classify traffic accurately
* Identify suspicious or anomalous behavior

---

## 🎯 Objectives

* To capture and preprocess network traffic data
* To build a machine learning model for traffic classification
* To develop a web-based interface for user interaction
* To improve network monitoring efficiency

---

## 🏗️ System Architecture

The system is designed in the following stages:

1. **Data Collection**

   * Network packets are captured using Wireshark

2. **Data Preprocessing**

   * Raw packet data is converted into structured CSV format
   * Feature extraction is performed

3. **Model Training**

   * Machine learning models are trained using the dataset
   * Training is done in Jupyter Notebook

4. **Model Integration**

   * Trained model is saved and integrated into Flask backend

5. **Web Application**

   * User uploads or inputs data
   * Model predicts traffic type
   * Results are displayed on the web interface

---

## 🛠️ Technologies Used

### Programming Language

* Python

### Libraries

* Pandas
* NumPy
* Scikit-learn
* Matplotlib / Seaborn (for visualization)

### Tools

* Wireshark (for packet capture)
* Jupyter Notebook (for model training)

### Framework

* Flask (Backend Web Framework)

### Frontend

* HTML, CSS, JavaScript

---

## 📂 Project Structure

```
project/
│
├── app.py                      # Main Flask application
├── database.py                # Database connection and logic
├── README.md                  # Project documentation
├── requirements.txt           # Dependencies
│
├── models/                    # Stored machine learning models
├── routes/                    # API routes and endpoints
├── utils/                     # Helper functions
│
├── templates/                 # HTML files (UI)
├── static/                    # CSS, JS, images
│
├── traffic-classification.ipynb   # Model training notebook
```

---

## ▶️ Installation and Setup

### Step 1: Clone or Download Project

Download the project folder and open it in your system.

### Step 2: Install Dependencies

Run the following command in terminal:

pip install -r requirements.txt

### Step 3: Run the Application

python app.py

### Step 4: Open in Browser

http://localhost:5000

---

## 📊 Dataset Description

* Network traffic is captured using Wireshark
* Data is exported into CSV format
* Features may include:

  * Packet length
  * Protocol type
  * Source/Destination IP
  * Time-based features

---

## ⚙️ Working of the System

1. User accesses the web interface
2. Inputs network data or uploads dataset
3. Backend processes the data
4. Machine learning model predicts traffic category
5. Result is displayed on the UI

---

## 🚀 Features

* Machine Learning-based classification
* User-friendly web interface
* Modular code structure
* Easy to extend and deploy

---

## 🔍 Novelty of the Project

* Uses real-time captured network data instead of synthetic datasets
* Integrates ML model with a web-based system
* Provides an end-to-end pipeline from data capture to prediction
* Lightweight implementation suitable for academic environments

---

## 📈 Advantages

* Faster and automated traffic analysis
* Reduces manual effort
* Scalable and flexible architecture
* Can be extended for real-time systems

---

## ⚠️ Limitations

* Accuracy depends on dataset quality
* Not fully real-time (depends on input method)
* Limited to trained traffic categories

---

## 🔮 Future Scope

* Real-time traffic monitoring system
* Integration with Intrusion Detection Systems (IDS)
* Use of Deep Learning for higher accuracy
* Deployment on cloud platforms

---

## 📌 Conclusion

This project demonstrates how machine learning can be effectively applied to network traffic classification. It provides a scalable and user-friendly solution for analyzing network data and lays the foundation for advanced security systems.
