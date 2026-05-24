from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)
app.secret_key = "bloodlink_hackathon_2024"

# ── Demo Data ──────────────────────────────────────────────────────────────────

DONORS = [
    {"id": 1, "name": "Aarav Sharma", "blood_group": "A+", "city": "Mumbai", "phone": "+91 98201 11111", "age": 28, "available": True, "donations": 12},
    {"id": 2, "name": "Priya Patel", "blood_group": "O+", "city": "Delhi", "phone": "+91 98201 22222", "age": 24, "available": True, "donations": 7},
    {"id": 3, "name": "Rohit Verma", "blood_group": "B+", "city": "Bangalore", "phone": "+91 98201 33333", "age": 32, "available": False, "donations": 20},
    {"id": 4, "name": "Sneha Iyer", "blood_group": "AB+", "city": "Chennai", "phone": "+91 98201 44444", "age": 26, "available": True, "donations": 5},
    {"id": 5, "name": "Kiran Mehta", "blood_group": "O-", "city": "Hyderabad", "phone": "+91 98201 55555", "age": 35, "available": True, "donations": 18},
    {"id": 6, "name": "Anjali Singh", "blood_group": "A-", "city": "Pune", "phone": "+91 98201 66666", "age": 29, "available": True, "donations": 9},
    {"id": 7, "name": "Vikram Nair", "blood_group": "B-", "city": "Kolkata", "phone": "+91 98201 77777", "age": 41, "available": False, "donations": 31},
    {"id": 8, "name": "Meera Reddy", "blood_group": "AB-", "city": "Ahmedabad", "phone": "+91 98201 88888", "age": 22, "available": True, "donations": 2},
    {"id": 9, "name": "Suresh Kumar", "blood_group": "A+", "city": "Jaipur", "phone": "+91 98201 99999", "age": 38, "available": True, "donations": 14},
    {"id": 10, "name": "Divya Gupta", "blood_group": "O+", "city": "Lucknow", "phone": "+91 98202 10101", "age": 27, "available": True, "donations": 6},
    {"id": 11, "name": "Arjun Das", "blood_group": "B+", "city": "Surat", "phone": "+91 98202 11111", "age": 33, "available": False, "donations": 11},
    {"id": 12, "name": "Pooja Joshi", "blood_group": "AB+", "city": "Nagpur", "phone": "+91 98202 22222", "age": 31, "available": True, "donations": 8},
]

ACCEPTORS = [
    {"id": 1, "name": "Rahul Kapoor", "blood_group": "O-", "city": "Delhi", "hospital": "AIIMS Delhi", "urgency": "Critical", "units": 2, "contact": "+91 99001 11111", "reason": "Surgery"},
    {"id": 2, "name": "Lalita Devi", "blood_group": "A+", "city": "Mumbai", "hospital": "KEM Hospital", "urgency": "High", "units": 1, "contact": "+91 99001 22222", "reason": "Accident"},
    {"id": 3, "name": "Mohammed Ali", "blood_group": "B+", "city": "Bangalore", "hospital": "Manipal Hospital", "urgency": "Medium", "units": 3, "contact": "+91 99001 33333", "reason": "Thalassemia"},
    {"id": 4, "name": "Sunita Rao", "blood_group": "AB-", "city": "Chennai", "hospital": "Apollo Chennai", "urgency": "Critical", "units": 2, "contact": "+91 99001 44444", "reason": "Cancer Treatment"},
    {"id": 5, "name": "Deepak Tiwari", "blood_group": "O+", "city": "Hyderabad", "hospital": "Yashoda Hospital", "urgency": "Low", "units": 1, "contact": "+91 99001 55555", "reason": "Anemia"},
    {"id": 6, "name": "Kavitha Menon", "blood_group": "B-", "city": "Kochi", "hospital": "Amrita Institute", "urgency": "High", "units": 4, "contact": "+91 99001 66666", "reason": "Heart Surgery"},
    {"id": 7, "name": "Ravi Shankar", "blood_group": "A-", "city": "Pune", "hospital": "Ruby Hall Clinic", "urgency": "Medium", "units": 2, "contact": "+91 99001 77777", "reason": "Kidney Transplant"},
    {"id": 8, "name": "Nisha Agarwal", "blood_group": "AB+", "city": "Jaipur", "hospital": "SMS Hospital", "urgency": "Low", "units": 1, "contact": "+91 99001 88888", "reason": "Childbirth"},
]

HOSPITALS = [
    {"id": 1, "name": "AIIMS Delhi", "city": "New Delhi", "address": "Ansari Nagar, New Delhi - 110029", "beds": 2478, "blood_bank": True, "contact": "+91 11 2658 8500", "emergency": "24/7", "type": "Government", "rating": 4.8},
    {"id": 2, "name": "Apollo Hospital", "city": "Chennai", "address": "21 Greams Lane, Chennai - 600006", "beds": 700, "blood_bank": True, "contact": "+91 44 2829 3333", "emergency": "24/7", "type": "Private", "rating": 4.7},
    {"id": 3, "name": "KEM Hospital", "city": "Mumbai", "address": "Acharya Donde Marg, Parel, Mumbai - 400012", "beds": 1800, "blood_bank": True, "contact": "+91 22 2410 7000", "emergency": "24/7", "type": "Government", "rating": 4.5},
    {"id": 4, "name": "Manipal Hospital", "city": "Bangalore", "address": "98 HAL Airport Rd, Bangalore - 560017", "beds": 650, "blood_bank": True, "contact": "+91 80 2502 4444", "emergency": "24/7", "type": "Private", "rating": 4.6},
    {"id": 5, "name": "Yashoda Hospital", "city": "Hyderabad", "address": "Raj Bhavan Rd, Somajiguda, Hyderabad - 500082", "beds": 440, "blood_bank": True, "contact": "+91 40 4567 4567", "emergency": "24/7", "type": "Private", "rating": 4.4},
    {"id": 6, "name": "SMS Hospital", "city": "Jaipur", "address": "JLN Marg, Jaipur - 302004", "beds": 2200, "blood_bank": True, "contact": "+91 141 251 8888", "emergency": "24/7", "type": "Government", "rating": 4.3},
    {"id": 7, "name": "Ruby Hall Clinic", "city": "Pune", "address": "40 Sassoon Rd, Pune - 411001", "beds": 450, "blood_bank": False, "contact": "+91 20 6645 5555", "emergency": "24/7", "type": "Private", "rating": 4.5},
    {"id": 8, "name": "Amrita Institute", "city": "Kochi", "address": "AIMS Ponekkara, Kochi - 682041", "beds": 1350, "blood_bank": True, "contact": "+91 484 280 1234", "emergency": "24/7", "type": "Private", "rating": 4.9},
]

PATIENTS = [
    {"id": 1, "name": "Aryan Khanna", "age": 45, "blood_group": "O-", "hospital": "AIIMS Delhi", "ward": "ICU", "doctor": "Dr. S. Mehta", "status": "Emergency", "admitted": "2024-01-15", "condition": "Post-operative care"},
    {"id": 2, "name": "Geeta Bai", "age": 62, "blood_group": "A+", "hospital": "KEM Hospital", "ward": "Cardiac", "doctor": "Dr. R. Joshi", "status": "Stable", "admitted": "2024-01-18", "condition": "Cardiac surgery recovery"},
    {"id": 3, "name": "Imran Sheikh", "age": 29, "blood_group": "B+", "hospital": "Manipal Hospital", "ward": "General", "doctor": "Dr. P. Nair", "status": "Recovering", "admitted": "2024-01-20", "condition": "Road accident injuries"},
    {"id": 4, "name": "Lakshmi Pillai", "age": 38, "blood_group": "AB-", "hospital": "Apollo Hospital", "ward": "Oncology", "doctor": "Dr. K. Rajan", "status": "Critical", "admitted": "2024-01-10", "condition": "Leukemia treatment"},
    {"id": 5, "name": "Sanjay Dubey", "age": 55, "blood_group": "O+", "hospital": "Yashoda Hospital", "ward": "Nephrology", "doctor": "Dr. A. Reddy", "status": "Stable", "admitted": "2024-01-22", "condition": "Kidney disease management"},
    {"id": 6, "name": "Fatima Begum", "age": 33, "blood_group": "B-", "hospital": "Amrita Institute", "ward": "Maternity", "doctor": "Dr. S. Krishnan", "status": "Recovering", "admitted": "2024-01-21", "condition": "Post-delivery complications"},
]

BLOOD_BANK = [
    {"blood_group": "A+", "units": 45, "max_units": 100, "last_updated": "Today", "status": "Available"},
    {"blood_group": "A-", "units": 12, "max_units": 50, "last_updated": "Today", "status": "Low"},
    {"blood_group": "B+", "units": 68, "max_units": 100, "last_updated": "Today", "status": "Available"},
    {"blood_group": "B-", "units": 8, "max_units": 50, "last_updated": "Yesterday", "status": "Critical"},
    {"blood_group": "O+", "units": 80, "max_units": 100, "last_updated": "Today", "status": "Available"},
    {"blood_group": "O-", "units": 5, "max_units": 50, "last_updated": "Yesterday", "status": "Critical"},
    {"blood_group": "AB+", "units": 30, "max_units": 75, "last_updated": "Today", "status": "Available"},
    {"blood_group": "AB-", "units": 4, "max_units": 30, "last_updated": "2 days ago", "status": "Critical"},
]

BLOOD_TYPES = [
    {"group": "A+", "can_donate_to": ["A+", "AB+"], "can_receive_from": ["A+", "A-", "O+", "O-"], "population": "30%", "rh": "Positive", "desc": "Most common after O+. Important for regular donation."},
    {"group": "A-", "can_donate_to": ["A+", "A-", "AB+", "AB-"], "can_receive_from": ["A-", "O-"], "population": "6%", "rh": "Negative", "desc": "Universal plasma donor. Rare and valuable for Rh-negative patients."},
    {"group": "B+", "can_donate_to": ["B+", "AB+"], "can_receive_from": ["B+", "B-", "O+", "O-"], "population": "9%", "rh": "Positive", "desc": "Common in South Asian populations. Great compatibility."},
    {"group": "B-", "can_donate_to": ["B+", "B-", "AB+", "AB-"], "can_receive_from": ["B-", "O-"], "population": "2%", "rh": "Negative", "desc": "Rare blood type. Donors are highly valuable for multiple recipients."},
    {"group": "O+", "can_donate_to": ["A+", "B+", "O+", "AB+"], "can_receive_from": ["O+", "O-"], "population": "38%", "rh": "Positive", "desc": "Most common blood type. Can donate to all positive blood types."},
    {"group": "O-", "can_donate_to": ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], "can_receive_from": ["O-"], "population": "7%", "rh": "Negative", "desc": "Universal donor. Critical for emergency situations and newborns."},
    {"group": "AB+", "can_donate_to": ["AB+"], "can_receive_from": ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"], "population": "3%", "rh": "Positive", "desc": "Universal plasma donor. Can receive from any blood type."},
    {"group": "AB-", "can_donate_to": ["AB+", "AB-"], "can_receive_from": ["A-", "B-", "O-", "AB-"], "population": "1%", "rh": "Negative", "desc": "Rarest blood type. Universal plasma donor and vital for rare patients."},
]

STATS = {"total_donors": 15420, "lives_saved": 48300, "hospitals": 230, "cities": 85}

TESTIMONIALS = [
    {"name": "Dr. Anjali Bose", "role": "Senior Hematologist, AIIMS", "text": "BloodLink has revolutionized how we connect donors with patients. Response time has dropped by 60% in critical cases.", "avatar": "AB"},
    {"name": "Rakesh Tiwari", "role": "Regular Donor, Mumbai", "text": "I've donated 15 times through BloodLink. The platform makes it so easy to find where my blood type is needed most.", "avatar": "RT"},
    {"name": "Priya Chandran", "role": "Patient Family Member", "text": "When my father needed O- blood urgently, BloodLink connected us with 3 donors within 2 hours. It saved his life.", "avatar": "PC"},
]

# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", stats=STATS, testimonials=TESTIMONIALS)

@app.route("/donors")
def donors():
    blood_groups = sorted(set(d["blood_group"] for d in DONORS))
    cities = sorted(set(d["city"] for d in DONORS))
    return render_template("donors.html", donors=DONORS, blood_groups=blood_groups, cities=cities)

@app.route("/acceptors")
def acceptors():
    return render_template("acceptors.html", acceptors=ACCEPTORS)

@app.route("/hospitals")
def hospitals():
    return render_template("hospitals.html", hospitals=HOSPITALS)

@app.route("/patients")
def patients():
    return render_template("patients.html", patients=PATIENTS)

@app.route("/blood-bank")
def blood_bank():
    total_units = sum(b["units"] for b in BLOOD_BANK)
    critical = [b for b in BLOOD_BANK if b["status"] == "Critical"]
    return render_template("blood_bank.html", blood_bank=BLOOD_BANK, total_units=total_units, critical_count=len(critical))

@app.route("/blood-types")
def blood_types():
    all_groups = [b["group"] for b in BLOOD_TYPES]
    return render_template("blood_types.html", blood_types=BLOOD_TYPES, all_groups=all_groups)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
