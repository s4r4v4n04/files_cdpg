# Import required libraries
import pandas as pd
import random

# Sample existing data
names = ["Aarav Sharma", "Vivaan Iyer", "Diya Patel", "Rohan Nair", "Ishita Mehta",
         "Ananya Rao", "Kiran Das", "Saanvi Reddy", "Aditya Verma", "Meera Pillai"]
blood_groups = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
diseases = ["Diabetes", "Hypertension", "Asthma", "Tuberculosis", "COVID-19",
            "Migraine", "Arthritis", "Heart Disease", "Allergy", "Depression"]
hospitals = ["Apollo Hospital", "Fortis Healthcare", "AIIMS", "Narayana Health",
             "Max Healthcare", "Manipal Hospital", "Medanta", "CMC Vellore"]
cities = ["Delhi", "Mumbai", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
streets = ["MG Road", "Brigade Road", "Park Street", "Anna Salai", "Charminar Lane", "Marine Drive"]

# Generate initial dataset
data = []
for i in range(50):
    name = random.choice(names)
    phone = f"+91-{random.randint(6000000000, 9999999999)}"
    age = random.randint(1, 90)
    address = f"{random.randint(101,999)}, {random.choice(streets)}, {random.choice(cities)}"
    blood_group = random.choice(blood_groups)
    disease = random.choice(diseases)
    hospital = random.choice(hospitals)
    doctor = f"Dr. {random.choice(['Ramesh', 'Priya', 'Suresh', 'Anita', 'Raj', 'Kavita'])}"
    admission_date = f"{random.randint(1,28)}/{random.randint(1,12)}/2024"
    discharge_date = f"{random.randint(1,28)}/{random.randint(1,12)}/2024"
    insurance_provider = random.choice(["ICICI Lombard", "HDFC Ergo", "Star Health", "New India Assurance", "Religare Health"])
    insured = random.choice(["Yes", "No"])
    data.append([name, phone, age, address, blood_group, disease, hospital, doctor, admission_date, discharge_date, insurance_provider, insured])

# Create DataFrame
columns = ["Name", "Phone No", "Age", "Address", "Blood Group", "Disease", "Hospital",
           "Doctor", "Admission Date", "Discharge Date", "Insurance Provider", "Insured"]
df = pd.DataFrame(data, columns=columns)

# Additional fields data
operation_types = ["Surgery", "Physiotherapy", "Chemotherapy", "Dialysis", "None"]
wards = [f"W{random.randint(100, 500)}" for _ in range(50)]
nurse_names = ["Anjali", "Sunita", "Pooja", "Rohini", "Sneha", "Kavya", "Meena"]
nurses = [f"Nurse {name}" for name in (nurse_names * 8)[:50]]
prescription = ["Yes", "No"]
follow_up_dates = [f"{random.randint(1,28)}/{random.randint(1,12)}/2025" for _ in range(50)]
joining_dates = [f"{random.randint(1,28)}/{random.randint(1,12)}/2024" for _ in range(50)]
ending_dates = [f"{random.randint(1,28)}/{random.randint(1,12)}/2024" for _ in range(50)]

# Add new attributes to existing DataFrame
df["Type of Operation"] = [random.choice(operation_types) for _ in range(50)]
df["Ward/Room No"] = wards
df["Attending Nurse"] = nurses
df["Prescription Given"] = [random.choice(prescription) for _ in range(50)]
df["Follow-up Date"] = follow_up_dates
df["Joining Date"] = joining_dates
df["Ending Date"] = ending_dates

# Export to CSV for console use
df.to_csv("synthetic_medical_dataset.csv", index=False)
print("Synthetic medical dataset created and saved as 'synthetic_medical_dataset.csv'.")
