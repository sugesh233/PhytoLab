
# 🧠 PhytoLab  
**A Real-Time Plant Disease Detection System using Deep Learning**

**PhytoLab** is a Python-based web application that detects plant diseases from leaf images using a deep learning model (ResNet-50). It provides disease predictions, confidence scores, treatment recommendations, and visual explanations using Grad-CAM. Designed for agriculture support, research, and learning computer vision applications.

---

## 📌 Key Features

- 🌿 Upload plant leaf images for disease detection  
- 🧠 Deep learning model (ResNet-50) for classification  
- 🔥 Grad-CAM visualization to show model focus areas  
- 📊 Confidence scores and top predictions  
- 💊 Detailed treatment (organic & chemical) suggestions  
- 📚 Built-in disease encyclopedia (38 plant diseases)  
- 📈 Training statistics and model performance visualization  
- 🛠️ Fully standalone (no database or external API required)  

---

## 📁 Project Structure

```bash
PhytoLab/
├── app.py                 # Main Flask application :contentReference[oaicite:0]{index=0}
├── disease_data.py        # Disease information dataset (38 classes) :contentReference[oaicite:1]{index=1}
├── requirements.txt       # Project dependencies :contentReference[oaicite:2]{index=2}
````

---

## 🚀 Getting Started

### 📦 Requirements

* Python 3.8 or later
* pip (Python package manager)

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

1. Clone the repository:

```bash
git clone https://github.com/sugesh233/PhytoLab.git
cd PhytoLab
```

2. Run the application:

```bash
python app.py
```

3. Open your browser and go to:

```
http://localhost:5000
```

---

## 🔍 How It Works

* **Image Upload** → User uploads plant leaf image
* **Preprocessing** → Image resized and normalized
* **Prediction** → ResNet-50 model classifies disease
* **Grad-CAM** → Highlights important regions in the image
* **Results** → Shows disease name, confidence, and treatments

---

## 🌱 Supported Crops

Apple, Blueberry, Cherry, Corn, Grape, Orange, Peach, Bell Pepper, Potato, Raspberry, Soybean, Squash, Strawberry, Tomato

---

## 📊 Model Details

* Architecture: ResNet-50
* Classes: 38 plant diseases
* Dataset: PlantVillage
* Framework: PyTorch

---

## ⚠️ Note

* First run may download model weights (~100MB)
* Predictions for unsupported plants may have low confidence

---

## 🛡️ License

This project is licensed under the MIT License.
See `LICENSE` for more information.

---

## 👤 Author

Developed by [Sugesh](https://github.com/sugesh233)


---

