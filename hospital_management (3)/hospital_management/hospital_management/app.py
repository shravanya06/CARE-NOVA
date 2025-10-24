from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# ---------- DATABASE SETUP ----------
def init_db():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS patients (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    age INTEGER,
                    gender TEXT,
                    contact TEXT,
                    disease TEXT)''')

    c.execute('''CREATE TABLE IF NOT EXISTS doctors (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    specialization TEXT,
                    contact TEXT)''')

    c.execute('''CREATE TABLE IF NOT EXISTS appointments (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    patient_id INTEGER,
                    doctor_id INTEGER,
                    date TEXT,
                    status TEXT,
                    FOREIGN KEY (patient_id) REFERENCES patients(id),
                    FOREIGN KEY (doctor_id) REFERENCES doctors(id))''')
    conn.commit()
    conn.close()


# ---------- ROUTES ----------

@app.route('/')
def home():
    return render_template('index.html')

# ----- PATIENTS -----
@app.route('/add_patient', methods=['GET', 'POST'])
def add_patient():
    if request.method == 'POST':
        data = (
            request.form['name'],
            request.form['age'],
            request.form['gender'],
            request.form['contact'],
            request.form['disease']
        )
        conn = sqlite3.connect('hospital.db')
        c = conn.cursor()
        c.execute("INSERT INTO patients (name, age, gender, contact, disease) VALUES (?, ?, ?, ?, ?)", data)
        conn.commit()
        conn.close()
        return redirect('/patients')
    return render_template('add_patient.html')

@app.route('/patients')
def view_patients():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("SELECT * FROM patients")
    patients = c.fetchall()
    conn.close()
    return render_template('patients.html', patients=patients)

@app.route('/delete_patient/<int:id>')
def delete_patient(id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/patients')


# ----- DOCTORS -----
@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        data = (
            request.form['name'],
            request.form['specialization'],
            request.form['contact']
        )
        conn = sqlite3.connect('hospital.db')
        c = conn.cursor()
        c.execute("INSERT INTO doctors (name, specialization, contact) VALUES (?, ?, ?)", data)
        conn.commit()
        conn.close()
        return redirect('/doctors')
    return render_template('add_doctor.html')

@app.route('/doctors')
def view_doctors():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("SELECT * FROM doctors")
    doctors = c.fetchall()
    conn.close()
    return render_template('doctors.html', doctors=doctors)

@app.route('/delete_doctor/<int:id>')
def delete_doctor(id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM doctors WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/doctors')


# ----- APPOINTMENTS -----
@app.route('/book_appointment', methods=['GET', 'POST'])
def book_appointment():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("SELECT id, name FROM patients")
    patients = c.fetchall()
    c.execute("SELECT id, name FROM doctors")
    doctors = c.fetchall()

    if request.method == 'POST':
        data = (
            request.form['patient_id'],
            request.form['doctor_id'],
            request.form['date'],
            request.form['status']
        )
        c.execute("INSERT INTO appointments (patient_id, doctor_id, date, status) VALUES (?, ?, ?, ?)", data)
        conn.commit()
        conn.close()
        return redirect('/appointments')

    conn.close()
    return render_template('book_appointment.html', patients=patients, doctors=doctors)

@app.route('/appointments')
def view_appointments():
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute('''SELECT a.id, p.name, d.name, a.date, a.status
                 FROM appointments a
                 JOIN patients p ON a.patient_id = p.id
                 JOIN doctors d ON a.doctor_id = d.id''')
    appointments = c.fetchall()
    conn.close()
    return render_template('appointments.html', appointments=appointments)

@app.route('/delete_appointment/<int:id>')
def delete_appointment(id):
    conn = sqlite3.connect('hospital.db')
    c = conn.cursor()
    c.execute("DELETE FROM appointments WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/appointments')


if __name__ == '__main__':
    init_db()
    app.run(debug=False, host='127.0.0.1', port=5000)
