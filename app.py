from flask import Flask, render_template, request, redirect, url_for, send_file, flash
import csv
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

CSV_FILE = "patients.csv"
FIELDS = [
    "Patient_ID", "Full_Name", "Age", "Gender", "Phone", "Address",
    "Date_of_Visit", "Doctor", "Disease", "Prescription",
    "Payment_Status", "Remarks"
]


def init_csv():
    """Create CSV file with headers if it does not exist."""
    if not os.path.exists(CSV_FILE):
        with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()


def read_patients():
    init_csv()
    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def write_patients(patients):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(patients)


def generate_patient_id():
    patients = read_patients()
    if not patients:
        return "P001"
    numbers = []
    for patient in patients:
        pid = patient.get("Patient_ID", "")
        if pid.startswith("P") and pid[1:].isdigit():
            numbers.append(int(pid[1:]))
    next_num = max(numbers, default=0) + 1
    return f"P{next_num:03d}"


def validate_form(data):
    errors = []
    if not data.get("Full_Name", "").strip():
        errors.append("Full name is required.")
    if not data.get("Age", "").isdigit() or not (0 < int(data.get("Age", "0")) <= 120):
        errors.append("Age must be a valid number between 1 and 120.")
    if not data.get("Phone", "").isdigit() or len(data.get("Phone", "")) != 10:
        errors.append("Phone number must be 10 digits.")
    if not data.get("Date_of_Visit", "").strip():
        errors.append("Date of visit is required.")
    return errors


@app.route("/")
def index():
    query = request.args.get("q", "").strip().lower()
    patients = read_patients()

    if query:
        patients = [
            p for p in patients
            if query in p.get("Patient_ID", "").lower()
            or query in p.get("Full_Name", "").lower()
            or query in p.get("Phone", "").lower()
            or query in p.get("Doctor", "").lower()
            or query in p.get("Disease", "").lower()
        ]

    return render_template("index.html", patients=patients, query=query)


@app.route("/add", methods=["GET", "POST"])
def add_patient():
    if request.method == "POST":
        patient = {field: request.form.get(field, "").strip() for field in FIELDS}
        patient["Patient_ID"] = generate_patient_id()

        errors = validate_form(patient)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("form.html", patient=patient, action="Add")

        patients = read_patients()
        patients.append(patient)
        write_patients(patients)
        flash("Patient record added successfully.", "success")
        return redirect(url_for("index"))

    patient = {field: "" for field in FIELDS}
    patient["Date_of_Visit"] = datetime.today().strftime("%Y-%m-%d")
    return render_template("form.html", patient=patient, action="Add")


@app.route("/edit/<patient_id>", methods=["GET", "POST"])
def edit_patient(patient_id):
    patients = read_patients()
    patient = next((p for p in patients if p["Patient_ID"] == patient_id), None)

    if not patient:
        flash("Patient record not found.", "error")
        return redirect(url_for("index"))

    if request.method == "POST":
        updated_patient = {field: request.form.get(field, "").strip() for field in FIELDS}
        updated_patient["Patient_ID"] = patient_id

        errors = validate_form(updated_patient)
        if errors:
            for error in errors:
                flash(error, "error")
            return render_template("form.html", patient=updated_patient, action="Edit")

        for i, p in enumerate(patients):
            if p["Patient_ID"] == patient_id:
                patients[i] = updated_patient
                break
        write_patients(patients)
        flash("Patient record updated successfully.", "success")
        return redirect(url_for("index"))

    return render_template("form.html", patient=patient, action="Edit")


@app.route("/delete/<patient_id>", methods=["POST"])
def delete_patient(patient_id):
    patients = read_patients()
    updated_patients = [p for p in patients if p["Patient_ID"] != patient_id]
    write_patients(updated_patients)
    flash("Patient record deleted successfully.", "success")
    return redirect(url_for("index"))


@app.route("/export")
def export_csv():
    init_csv()
    return send_file(CSV_FILE, as_attachment=True)


if __name__ == "__main__":
    init_csv()
    app.run(debug=True, host="127.0.0.1", port=8000)
    
