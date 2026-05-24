# 🩸 BloodLink — Blood Donation Web Application

A premium hackathon-grade blood donation web app built with **Python Flask**, **Bootstrap 5**, **Glassmorphism UI**, and smooth animations.

---

## 🚀 Quick Start

### 1. Extract the ZIP
```bash
unzip bloodlink.zip
cd bloodlink
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python app.py
```

### 5. Open in browser
```
http://127.0.0.1:5000
```

---

## 📁 Project Structure

```
bloodlink/
├── app.py                  # Flask backend + all demo data
├── requirements.txt
├── README.md
├── templates/
│   ├── base.html           # Base layout (navbar, footer)
│   ├── index.html          # Home page
│   ├── donors.html         # Donor listing + search/filter
│   ├── acceptors.html      # Blood requests
│   ├── hospitals.html      # Hospital directory
│   ├── patients.html       # Patient details
│   ├── blood_bank.html     # Live blood stock inventory
│   └── blood_types.html    # Compatibility guide
└── static/
    ├── css/
    │   └── style.css       # Full custom theme + animations
    └── js/
        └── main.js         # Interactions, counters, scroll FX
```

---

## ✨ Features

| Feature | Details |
|---|---|
| 🏠 Home | Animated hero, stats, features, testimonials, CTA |
| 👤 Donors | Live search + filter by blood group & city |
| 🩺 Acceptors | Urgency-tagged blood requests |
| 🏥 Hospitals | 8 partner hospitals with ratings |
| 🧑 Patients | Patient records with emergency alerts |
| 🩸 Blood Bank | Animated progress bars + stock levels |
| 🔬 Blood Types | Full compatibility matrix + info cards |

---

## 🎨 Tech Stack

- **Backend**: Python Flask (no database, no API — session data only)
- **Frontend**: Bootstrap 5, Vanilla JS, Custom CSS
- **Fonts**: Playfair Display + DM Sans
- **Icons**: Bootstrap Icons
- **Design**: Glassmorphism, gradient themes, 3D hover effects

---

## 📱 Responsive
Works on mobile, tablet, and desktop. Tested on Chrome, Firefox, Safari.

---

*Built for Hackathon 2024 — BloodLink Team* 🩸
