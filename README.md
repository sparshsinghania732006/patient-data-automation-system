# Patient Data Automation System

A simple Flask-based office automation project to manage patient records using CSV storage.

## Features

- Add patient records
- Store data in a CSV file
- View all patient records
- Search by patient ID, name, phone, doctor, or disease
- Edit patient details
- Delete patient records
- Export CSV file
- Basic form validation

## Technologies Used

- Python
- Flask
- HTML
- CSS
- CSV file handling

## Project Structure

```text
Patient-Automation-System/
├── app.py
├── patients.csv
├── templates/
│   ├── base.html
│   ├── index.html
│   └── form.html
├── static/
│   └── style.css
└── README.md
```

## How to Run

1. Install Flask:

```bash
pip install flask
```

2. Run the project:

```bash
python app.py
```

3. Open this URL in your browser:

```text
http://127.0.0.1:5000
```

## CSV Fields

- Patient ID
- Full Name
- Age
- Gender
- Phone
- Address
- Date of Visit
- Doctor Assigned
- Disease / Problem
- Prescription
- Payment Status
- Remarks

## Security Notes

This project handles patient information, so the CSV file should not be uploaded publicly. In a real clinic or hospital system, authentication, encryption, secure backups, and access control should be added.
