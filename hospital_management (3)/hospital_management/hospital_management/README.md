# 🏥 Hospital Management System

A simple Flask-based web application for managing hospital operations including patients, doctors, and appointments.

## 📋 Features

- **Patient Management**: Add, view, and delete patient records
- **Doctor Management**: Add, view, and delete doctor records  
- **Appointment Booking**: Book appointments between patients and doctors
- **Appointment Management**: View and manage all appointments
- **SQLite Database**: Lightweight database for data storage
- **Bootstrap UI**: Modern and responsive user interface

## 🛠️ Prerequisites

Before running this application, make sure you have the following installed:

- **Python 3.7+** (tested with Python 3.13)
- **Flask** web framework
- **SQLite3** (usually comes with Python)

## 📦 Installation

### Step 1: Clone or Download the Project
```bash
# If you have git
git clone <repository-url>
cd hospital_management

# Or download and extract the project folder
```

### Step 2: Install Required Dependencies
```bash
# Install Flask
pip install flask

# Or if you have a requirements.txt file
pip install -r requirements.txt
```

### Step 3: Navigate to Project Directory
```bash
# Navigate to the hospital_management folder
cd hospital_management
```

## 🚀 Running the Application

### Method 1: Direct Python Execution
```bash
# Navigate to the project directory
cd hospital_management

# Run the application
python app.py
```

### Method 2: Using Flask Command (Alternative)
```bash
# Set Flask app environment variable
set FLASK_APP=app.py

# Run Flask
flask run
```

## 🌐 Accessing the Application

Once the application is running, you'll see output similar to:
```
* Serving Flask app 'app'
* Debug mode: off
WARNING: This is a development server. Do not use it in a production deployment.
* Running on http://127.0.0.1:5000
Press CTRL+C to quit
```

**Open your web browser and navigate to:** `http://127.0.0.1:5000` or `http://localhost:5000`

## 📱 Application Features

### Home Page (`/`)
- Main dashboard with navigation buttons
- Access to all system features

### Patient Management
- **Add Patient** (`/add_patient`): Add new patient records
- **View Patients** (`/patients`): List all patients with delete option
- **Delete Patient** (`/delete_patient/<id>`): Remove patient records

### Doctor Management  
- **Add Doctor** (`/add_doctor`): Add new doctor records
- **View Doctors** (`/doctors`): List all doctors with delete option
- **Delete Doctor** (`/delete_doctor/<id>`): Remove doctor records

### Appointment Management
- **Book Appointment** (`/book_appointment`): Create new appointments
- **View Appointments** (`/appointments`): List all appointments with delete option
- **Delete Appointment** (`/delete_appointment/<id>`): Remove appointment records

## 🗄️ Database Schema

The application uses SQLite database with the following tables:

### Patients Table
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT)
- `age` (INTEGER)
- `gender` (TEXT)
- `contact` (TEXT)
- `disease` (TEXT)

### Doctors Table
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT)
- `specialization` (TEXT)
- `contact` (TEXT)

### Appointments Table
- `id` (INTEGER PRIMARY KEY)
- `patient_id` (INTEGER, FOREIGN KEY)
- `doctor_id` (INTEGER, FOREIGN KEY)
- `date` (TEXT)
- `status` (TEXT)

## 🔧 Troubleshooting

### Common Issues and Solutions

#### 1. "No such file or directory" Error
```bash
# Make sure you're in the correct directory
cd hospital_management
# Verify app.py exists
dir app.py
```

#### 2. Flask Not Found Error
```bash
# Install Flask
pip install flask
```

#### 3. Port Already in Use
```bash
# If port 5000 is busy, Flask will show an error
# Kill the process using port 5000 or use a different port
# You can modify app.py to use a different port:
# app.run(debug=False, port=5001)
```

#### 4. Debug Mode Issues (Python 3.13+)
The application is configured to run without debug mode to avoid compatibility issues with newer Python versions. If you need debug mode, you can change `debug=False` to `debug=True` in `app.py`.

#### 5. PowerShell Command Issues
If you're using PowerShell and encounter issues with `&&` operator:
```powershell
# Use semicolon instead of &&
cd hospital_management; python app.py

# Or run commands separately
cd hospital_management
python app.py
```

## 📁 Project Structure

```
hospital_management/
├── app.py                 # Main Flask application
├── hospital.db           # SQLite database (created automatically)
├── README.md             # This documentation
└── templates/            # HTML templates
    ├── index.html        # Home page
    ├── add_patient.html  # Add patient form
    ├── patients.html     # Patients list
    ├── add_doctor.html   # Add doctor form
    ├── doctors.html      # Doctors list
    ├── book_appointment.html # Book appointment form
    └── appointments.html # Appointments list
```

## 🎯 Usage Workflow

1. **Start the Application**: Run `python app.py`
2. **Add Doctors**: Navigate to "Add Doctor" and enter doctor details
3. **Add Patients**: Navigate to "Add Patient" and enter patient details
4. **Book Appointments**: Use "Book Appointment" to schedule meetings
5. **Manage Records**: View and delete records as needed

## 🔒 Security Notes

- This is a development application
- No authentication or authorization implemented
- Database is stored locally in SQLite format
- Not suitable for production use without additional security measures

## 🆘 Support

If you encounter any issues:

1. Check that Python and Flask are properly installed
2. Ensure you're in the correct directory (`hospital_management`)
3. Verify all template files are present
4. Check the terminal output for error messages

## 📝 License

This project is for educational purposes. Feel free to modify and enhance as needed.

---

**Happy Hospital Management! 🏥**
