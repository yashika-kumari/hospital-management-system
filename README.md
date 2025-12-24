# 🏥 Hospital Management System

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![MySQL](https://img.shields.io/badge/MySQL-Database-orange.svg)
![Status](https://img.shields.io/badge/Status-Active-success.svg)

A comprehensive **Hospital Management System** built with Python and MySQL that manages hospital operations including patient registration, staff management, and COVID-19 vaccination scheduling.

---

## 📋 Table of Contents
- [Features](#-features)
- [System Flow](#-system-flow)
- [Database Schema](#-database-schema)
- [Installation](#-installation)
- [Usage](#-usage)
- [Technologies Used](#-technologies-used)
- [Project Structure](#-project-structure)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features

### 👤 Patient Management
- ✅ New patient registration
- ✅ Patient discharge
- ✅ Update patient details (ID, name, age, place, phone number)
- ✅ View all patient records

### 👨‍⚕️ Doctor Management
- ✅ Add new doctor entries
- ✅ Delete doctor records
- ✅ Update doctor information (ID, name, age, department, phone, salary, place)
- ✅ Advanced salary management (increase/decrease by percentage or value)
- ✅ View all doctor records

### 👩‍⚕️ Nurse Management
- ✅ Add new nurse entries
- ✅ Delete nurse records
- ✅ Update nurse information (ID, name, age, phone, place, salary)
- ✅ Flexible salary adjustments
- ✅ View all nurse records

### 👷 Worker Management
- ✅ Add new worker entries
- ✅ Delete worker records
- ✅ Update worker information
- ✅ Salary management options
- ✅ View all worker records

### 💉 COVID-19 Vaccination
- ✅ Book vaccination slots
- ✅ Record vaccination details (name, age, Aadhar, phone, gender, dose)
- ✅ Automatic appointment date calculation (2 days from booking)
- ✅ View vaccination records

---

## 🔄 System Flow

```mermaid
flowchart TD
    Start([🏥 Start Hospital Management System]) --> Welcome[Display Welcome Screen]
    Welcome --> MainMenu{Main Menu}
    
    MainMenu -->|Option 1| NewPatient[👤 New Patient Registration]
    MainMenu -->|Option 2| Admin[🔐 Admin Corner]
    MainMenu -->|Option 3| Vaccination[💉 COVID-19 Vaccination]
    MainMenu -->|Option 4| Records[📊 Staff & Patient Records]
    MainMenu -->|Option 5| Exit([👋 Exit System])
    
    NewPatient --> InputPatient[Enter Patient Details:<br/>ID, Name, Age, Place,<br/>Phone, Doctor, Fees]
    InputPatient --> SavePatient[(💾 Save to Patients Table)]
    SavePatient --> Confirm1[✅ Patient Admitted]
    Confirm1 --> MainMenu
    
    Admin --> AdminMenu{Select Category}
    AdminMenu -->|1| PatientOps[Patient Operations]
    AdminMenu -->|2| DoctorOps[👨‍⚕️ Doctor Operations]
    AdminMenu -->|3| NurseOps[👩‍⚕️ Nurse Operations]
    AdminMenu -->|4| WorkerOps[👷 Worker Operations]
    AdminMenu -->|5| BackToMain[↩️ Back to Main Menu]
    
    PatientOps --> PatientChoice{Choose Action}
    PatientChoice -->|Discharge| DischargePatient[🚪 Discharge Patient]
    PatientChoice -->|Edit| EditPatient[✏️ Edit Patient Details]
    DischargePatient --> ConfirmDischarge{Confirm Discharge?}
    ConfirmDischarge -->|Yes| DeletePatient[(🗑️ Delete from DB)]
    ConfirmDischarge -->|No| MainMenu
    DeletePatient --> MainMenu
    EditPatient --> UpdatePatient[(💾 Update Patient Record)]
    UpdatePatient --> MainMenu
    
    DoctorOps --> DoctorChoice{Choose Action}
    DoctorChoice -->|Entry| AddDoctor[➕ Add New Doctor]
    DoctorChoice -->|Delete| DeleteDoctor[🗑️ Delete Doctor]
    DoctorChoice -->|Edit| EditDoctor[✏️ Edit Doctor Details]
    AddDoctor --> SaveDoctor[(💾 Save to Doctors Table)]
    SaveDoctor --> MainMenu
    DeleteDoctor --> ConfirmDelete{Confirm Delete?}
    ConfirmDelete -->|Yes| RemoveDoctor[(🗑️ Remove from DB)]
    ConfirmDelete -->|No| MainMenu
    RemoveDoctor --> MainMenu
    EditDoctor --> DoctorEditMenu{What to Modify?}
    DoctorEditMenu --> SalaryOps{Salary?}
    SalaryOps -->|Yes| SalaryMenu[📈 Salary Options:<br/>Increase/Decrease by %/Value<br/>or Set New Value]
    SalaryOps -->|No| OtherEdit[Edit Other Fields]
    SalaryMenu --> UpdateDB1[(💾 Update Database)]
    OtherEdit --> UpdateDB1
    UpdateDB1 --> MainMenu
    
    NurseOps --> NurseActions[➕ Entry / 🗑️ Delete / ✏️ Edit]
    NurseActions --> ProcessNurse[(💾 Process Nurse Data)]
    ProcessNurse --> MainMenu
    
    WorkerOps --> WorkerActions[➕ Entry / 🗑️ Delete / ✏️ Edit]
    WorkerActions --> ProcessWorker[(💾 Process Worker Data)]
    ProcessWorker --> MainMenu
    
    Vaccination --> InputVaccination[Enter Vaccination Details:<br/>Name, Age, Aadhar,<br/>Phone, Gender, Dose]
    InputVaccination --> SaveVaccination[(💾 Save to Vaccination Table)]
    SaveVaccination --> CalcDate[📅 Calculate Appointment Date<br/>+2 Days from Today]
    CalcDate --> ShowDate[Display Vaccination Date<br/>& Time 11:00am - 3:00pm]
    ShowDate --> MainMenu
    
    Records --> RecordsMenu{Select Records}
    RecordsMenu -->|1| ShowPatients[📋 Display All Patients]
    RecordsMenu -->|2| ShowDoctors[📋 Display All Doctors]
    RecordsMenu -->|3| ShowNurses[📋 Display All Nurses]
    RecordsMenu -->|4| ShowWorkers[📋 Display All Workers]
    RecordsMenu -->|5| ShowVaccination[📋 Display Vaccination Records]
    RecordsMenu -->|6| BackToMain2[↩️ Back to Main Menu]
    
    ShowPatients --> FetchPatients[(📊 Fetch from Patients Table)]
    ShowDoctors --> FetchDoctors[(📊 Fetch from Doctors Table)]
    ShowNurses --> FetchNurses[(📊 Fetch from Nurses Table)]
    ShowWorkers --> FetchWorkers[(📊 Fetch from Workers Table)]
    ShowVaccination --> FetchVaccination[(📊 Fetch from Vaccination Table)]
    
    FetchPatients --> DisplayData[🖥️ Display Data]
    FetchDoctors --> DisplayData
    FetchNurses --> DisplayData
    FetchWorkers --> DisplayData
    FetchVaccination --> DisplayData
    DisplayData --> MainMenu
    
    BackToMain --> MainMenu
    BackToMain2 --> MainMenu
    
    style Start fill:#e1f5ff
    style Exit fill:#ffe1e1
    style MainMenu fill:#fff9e1
    style SavePatient fill:#e1ffe1
    style SaveDoctor fill:#e1ffe1
    style SaveVaccination fill:#e1ffe1
    style UpdateDB1 fill:#e1ffe1
    style Confirm1 fill:#c8ffc8
```

---

## 🗄️ Database Schema

The system uses MySQL database `yn_hospital` with the following tables:

### 📊 Tables Structure

#### 1. **Patients Table**
| Field | Type | Description |
|-------|------|-------------|
| `pid` | INT (Primary Key) | Patient ID |
| `name` | VARCHAR(20) | Patient Name |
| `age` | INT | Patient Age |
| `place` | VARCHAR(30) | Patient Address |
| `phone` | VARCHAR(20) | Phone Number |
| `doc` | VARCHAR(20) | Assigned Doctor |
| `fees` | INT | Medical Fees |

#### 2. **Doctors Table**
| Field | Type | Description |
|-------|------|-------------|
| `docid` | INT (Primary Key) | Doctor ID |
| `name` | VARCHAR(20) | Doctor Name |
| `age` | INT | Doctor Age |
| `dept` | VARCHAR(30) | Department |
| `phone` | VARCHAR(20) | Phone Number |
| `salary` | VARCHAR(10) | Salary |
| `place` | VARCHAR(30) | Address |

#### 3. **Nurses Table**
| Field | Type | Description |
|-------|------|-------------|
| `nid` | INT (Primary Key) | Nurse ID |
| `nurname` | VARCHAR(20) | Nurse Name |
| `age` | INT | Nurse Age |
| `phone` | VARCHAR(20) | Phone Number |
| `place` | VARCHAR(30) | Address |
| `salary` | VARCHAR(10) | Salary |

#### 4. **Workers Table**
| Field | Type | Description |
|-------|------|-------------|
| `wid` | INT (Primary Key) | Worker ID |
| `name` | VARCHAR(20) | Worker Name |
| `age` | INT | Worker Age |
| `place` | VARCHAR(30) | Address |
| `phone` | VARCHAR(20) | Phone Number |
| `salary` | VARCHAR(10) | Salary |

#### 5. **Vaccination Table**
| Field | Type | Description |
|-------|------|-------------|
| `name` | VARCHAR(20) | Vaccine Recipient Name |
| `age` | INT | Age |
| `aadharno` | VARCHAR(30) | Aadhar Number |
| `phone` | VARCHAR(20) | Phone Number |
| `gender` | CHAR(1) | Gender (M/F) |
| `dose` | VARCHAR(30) | Dose Number |

---

## 🚀 Installation

### Prerequisites
- 🐍 Python 3.x
- 🗄️ MySQL Server
- 📦 MySQL Connector for Python

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/Hospital-Management-System-SQL.git
   cd Hospital-Management-System-SQL
   ```

2. **Install MySQL Connector**
   ```bash
   pip install mysql-connector-python
   ```

3. **Configure MySQL**
   - Ensure MySQL server is running
   - Update the database credentials in the code:
   ```python
   con=sql.connect(host="localhost", user="root", passwd="your_password")
   ```

4. **Run the application**
   ```bash
   python "HospitalManagementSystemProject12C2022-2023 (1).py"
   ```

---

## 💻 Usage

### Main Menu Options

When you run the application, you'll see the main menu:

```
1: Sign up(new patient) in the hospital
2: ADMIN corner
3: Vaccination for Covid-19
4: Staff and patients record
5: Exit
```

### 👤 Option 1: Patient Registration
- Register new patients by entering their details
- System automatically saves to database

### 🔐 Option 2: Admin Corner
Access administrative functions:
- **Patient Management**: Discharge or edit patient details
- **Doctor Management**: Add, delete, or modify doctor records
- **Nurse Management**: Complete nurse information management
- **Worker Management**: Manage worker records and salaries

### 💉 Option 3: COVID-19 Vaccination
- Book vaccination slots
- Automatic appointment scheduling (2 days from booking)
- Time slot: 11:00 AM - 3:00 PM

### 📊 Option 4: Records View
View all records:
- Patient records
- Doctor records
- Nurse records
- Worker records
- Vaccination records

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| ![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) | Core Programming Language |
| ![MySQL](https://img.shields.io/badge/MySQL-4479A1?style=flat&logo=mysql&logoColor=white) | Database Management |
| ![mysql-connector](https://img.shields.io/badge/mysql--connector--python-Database%20Driver-orange) | Python-MySQL Integration |

---

## 📁 Project Structure

```
Hospital-Management-System-SQL/
│
├── HospitalManagementSystemProject12C2022-2023 (1).py    # Main application file
├── README.md                                               # Project documentation
└── .gitignore                                             # Git ignore file (recommended)
```

---

## 🌟 Features Highlight

### 💰 Advanced Salary Management
The system includes sophisticated salary management options:
- ➕ Increase by percentage
- ➖ Decrease by percentage
- ➕ Increase by fixed value
- ➖ Decrease by fixed value
- 🎯 Set specific value

### 🔒 Data Validation
- Confirmation prompts for critical operations (delete, discharge)
- Input validation for all user entries
- Database integrity maintained through primary keys

### 📅 Smart Scheduling
- Automatic calculation of vaccination dates
- Predefined time slots for vaccinations
- Uses Python's `datetime` module for accuracy

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. 🍴 Fork the repository
2. 🌿 Create a new branch (`git checkout -b feature/AmazingFeature`)
3. ✅ Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push to the branch (`git push origin feature/AmazingFeature`)
5. 🔄 Open a Pull Request

---

## 👩‍💻 Author

**Yashika Kumari**  

---

## 📝 License

This project is created as an educational project for school coursework.

---

## 🐛 Known Issues & Future Enhancements

### 🔧 Potential Improvements
- [ ] Add GUI using Tkinter or PyQt
- [ ] Implement user authentication and role-based access
- [ ] Add data export functionality (CSV/PDF reports)
- [ ] Implement appointment scheduling system
- [ ] Add billing and invoice generation
- [ ] Include medical history tracking
- [ ] Add dashboard with statistics and charts
- [ ] Implement backup and restore functionality

### 🐞 Known Issues
- Phone numbers stored as integers (consider using VARCHAR)
- Limited input validation
- No password protection for admin functions

---

## 📞 Support

For any questions or issues, please open an issue in the GitHub repository.

---

## 🙏 Acknowledgments

- Thanks to the Python and MySQL communities
- Inspired by real-world hospital management requirements
- Created as part of Computer Science curriculum

---

<div align="center">

### ⭐ Star this repository if you found it helpful!

Made with ❤️ by Yashika Kumari

</div>
