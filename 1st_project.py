import pandas as pd
import matplotlib.pyplot as plt

def read_csv(file_name):
    try:
        data = pd.read_csv(file_name)
        return data.to_dict(orient='records')
    except FileNotFoundError:
        return []

def write_csv(file_name, data):
    df = pd.DataFrame(data)
    df.to_csv(file_name, index=False)

def add_patient():
    patient_name = input("Enter Patient Name: ")
    patient_age = input("Enter Patient Age: ")
    patient_gender = input("Enter Patient Gender: ")

    while True:
        department_id = input("Enter Department ID: ")
        if validate_department_id(department_id):
            break
        else:
            print("Invalid Department ID. Please enter a valid one.")

    patient_id = len(patients_data) + 1

    patients_data.append({
        'PatientID': patient_id,
        'PatientName': patient_name,
        'Age': patient_age,
        'Gender': patient_gender,
        'DepartmentID': department_id
    })
    write_csv('patients.csv', patients_data)
    print("Patient added successfully.")

def add_doctor():
    doctor_name = input("Enter Doctor Name: ")
    specialization = input("Enter Specialization: ")
    salary = input("Enter Doctor's Salary: ")

    while True:
        department_id = input("Enter Department ID: ")
        if validate_department_id(department_id):
            break
        else:
            print("Invalid Department ID. Please enter a valid one.")

    doctor_id = len(doctors_data) + 1

    doctors_data.append({
        'DoctorID': doctor_id,
        'DoctorName': doctor_name,
        'Specialization': specialization,
        'Salary': salary,
        'DepartmentID': department_id
    })
    write_csv('doctors.csv', doctors_data)
    print("Doctor added successfully.")

def generate_top_and_lowest_salaries():
    sorted_doctors = sorted(doctors_data, key=lambda x: float(x['Salary']))

    print("\nTop 3 Highest Salaries:")
    for doctor in sorted_doctors[-3:]:
        print(f"Doctor ID: {doctor['DoctorID']}, Doctor Name: {doctor['DoctorName']}, "f"Specialization: {doctor['Specialization']}, Salary: {doctor['Salary']}")

    print("\nTop 3 Lowest Salaries:")
    for doctor in sorted_doctors[:3]:
        print(f"Doctor ID: {doctor['DoctorID']}, Doctor Name: {doctor['DoctorName']}, "f"Specialization: {doctor['Specialization']}, Salary: {doctor['Salary']}")

def add_department():
    department_name = input("Enter Department Name: ")

    departments_data.append({
        'DepartmentID': len(departments_data) + 1,  
        'DepartmentName': department_name
    })
    write_csv('departments.csv', departments_data)
    print("Department added successfully.")

def add_equipment():
    equipment_name = input("Enter Equipment Name: ")
    quantity = input("Enter Quantity: ")

    while True:
        department_id = input("Enter Department ID for the Equipment: ")
        if validate_department_id(department_id):
            break
        else:
            print("Invalid Department ID. Please enter a valid one.")

    equipment_id = len(equipment_data) + 1

    equipment_data.append({
        'EquipmentID': equipment_id,
        'EquipmentName': equipment_name,
        'Quantity': quantity,
        'DepartmentID': department_id
    })
    write_csv('equipments.csv', equipment_data)
    print("Equipment added successfully.")

def validate_department_id(department_id):
    for department in departments_data:
        if department['DepartmentID'] == int(department_id):
            return True
    return False

def generate_patient_report():
    for patient in patients_data:
        # Access DepartmentID safely to avoid KeyError from malformed CSVs
        dept_raw = None
        if isinstance(patient, dict):
            # try the expected key, then common variants
            dept_raw = patient.get('DepartmentID')
            if dept_raw is None:
                dept_raw = patient.get('Department Id') or patient.get('S.NO.') or patient.get('S. NO.')
        # Resolve department name (find_department_name handles invalid values)
        department_name = find_department_name(dept_raw)

        pid = patient.get('PatientID', 'Unknown') if isinstance(patient, dict) else 'Unknown'
        pname = patient.get('PatientName', 'Unknown') if isinstance(patient, dict) else 'Unknown'
        age = patient.get('Age', 'Unknown') if isinstance(patient, dict) else 'Unknown'
        gender = patient.get('Gender', 'Unknown') if isinstance(patient, dict) else 'Unknown'

        print(f"Patient ID: {pid}, Patient Name: {pname}, "
              f"Age: {age}, Gender: {gender}, Department: {department_name}")


def generate_doctor_graphical_report():
    """Generate a graphical report showing number of doctors per department."""
    doctor_counts = {}

    for doctor in doctors_data:
        dept_raw = None
        if isinstance(doctor, dict):
            dept_raw = doctor.get('DepartmentID')
            if dept_raw is None:
                dept_raw = doctor.get('Department Id') or doctor.get('S.NO.') or doctor.get('S. NO.')
        dept_name = find_department_name(dept_raw)
        if dept_name not in doctor_counts:
            doctor_counts[dept_name] = 0
        doctor_counts[dept_name] += 1

    print("\nDoctor Count by Department:")
    if not doctor_counts:
        print("No doctor data available to generate the report.")
        return
    for dep, cnt in doctor_counts.items():
        print(f"Department: {dep}, Doctors: {cnt}")

    while True:
        print("Choose one of the type: \n1. Line\n2. Bar")
        try:
            graphChoice = int(input("Enter your choice (1-2): "))
        except ValueError:
            print("Invalid Choice!!!")
            continue
        if graphChoice > 0 and graphChoice < 3:
            break
        else:
            print("Invalid Choice!!!")

    generate_bar_graph(doctor_counts, "Doctor Count by Department", "Department", "Number of Doctors", graphChoice)

def generate_doctor_report():
    for doctor in doctors_data:
        department_name = find_department_name(doctor['DepartmentID'])
        print(f"Doctor ID: {doctor['DoctorID']}, Doctor Name: {doctor['DoctorName']}, "
              f"Specialization: {doctor['Specialization']}, Salary: {doctor['Salary']}, "
              f"Department: {department_name}")

def generate_department_report():
    for department in departments_data:
        print(f"Department ID: {department['DepartmentID']}, Department Name: {department['DepartmentName']}")

def generate_department_equipment_report():
    department_equipment_count = {}

    for equipment in equipment_data:
        department_id = equipment['DepartmentID']
        department_name = find_department_name(department_id)

        if department_name not in department_equipment_count:
            department_equipment_count[department_name] = 0

        department_equipment_count[department_name] += int(equipment['Quantity'])

    print("\nDepartment Equipment Report:")
    for department_name, count in department_equipment_count.items():
        print(f"Department: {department_name}, Number of Equipments: {count}")

    while True:
        print("Choose one of the type: \n1. Line\n2. Bar")
        graphChoice = int(input("Enter your choice (1-2): "))
        if graphChoice > 0 and graphChoice < 3:
            break;
        else:
            print("Invalid Choice!!!")
    generate_bar_graph(department_equipment_count, "Department Equipment Report", "Department", "Number of Equipments", graphChoice)

def find_department_id(department_name):
    for department in departments_data:
        if department['DepartmentName'] == department_name:
            return department['DepartmentID']
    department_id = len(departments_data) + 1
    departments_data.append({
        'DepartmentID': department_id,
        'DepartmentName': department_name })
    write_csv('departments.csv', departments_data)
    return department_id

def find_department_name(department_id):
    # Be defensive: department_id may be missing or not an int (from messy CSVs)
    try:
        did = int(department_id)
    except (TypeError, ValueError):
        return "Unknown Department"

    for department in departments_data:
        # departments_data entries created by add_department use int DepartmentID
        if department.get('DepartmentID') == did:
            return department.get('DepartmentName', "Unknown Department")
    return "Unknown Department"

def generate_bar_graph(data, title, x_label, y_label, graphChoice):
    # Prepare labels and values
    departments = list(data.keys())
    counts = list(data.values())
    if not departments:
        print("No data to plot.")
        return

    # Wrap long department names to a max width to avoid overlapping labels
    def wrap_label(s, width=20):
        import textwrap
        return '\n'.join(textwrap.wrap(str(s), width=width))

    wrapped = [wrap_label(d, width=18) for d in departments]

    # Create a single figure and axes; avoid global plt.figure()/plt.clf() which can create extra empty windows
    fig, ax = plt.subplots(figsize=(max(8, len(departments) * 0.8), 6))

    if graphChoice == 1:
        # Line chart: rotate x labels to avoid overlap
        ax.plot(wrapped, counts, color='blue', marker='o')
        for label in ax.get_xticklabels():
            label.set_rotation(45)
            label.set_ha('right')
    elif graphChoice == 2:
        # Use horizontal bar chart so long names are readable
        y_pos = range(len(wrapped))
        ax.barh(y_pos, counts, color='blue')
        ax.set_yticks(list(y_pos))
        ax.set_yticklabels(wrapped)
        ax.invert_yaxis()  # largest at top
    else:
        print("Invalid")
        return

    ax.set_xlabel(x_label)
    ax.set_ylabel(y_label)
    ax.set_title(title)
    fig.tight_layout()
    plt.show()


def convert_patients_csv(original='patients.csv', cleaned='patients_cleaned.csv'):
    """Convert a messy patients CSV (with title rows) into a normalized CSV with
    headers: PatientID,PatientName,Age,Gender,DepartmentID.

    Strategy:
    - Read file without header (pandas header=None).
    - Find the first row where column 0 is an integer (S. NO.).
    - From that row onward, take column 0 as PatientID and column 1 as PatientName.
    - Write a cleaned CSV with empty Age/Gender/DepartmentID columns.
    """
    try:
        df = pd.read_csv(original, header=None, dtype=str, keep_default_na=False)
    except FileNotFoundError:
        return False

    start_idx = None
    for idx, row in df.iterrows():
        first = str(row.iloc[0]).strip()
        # check if first cell looks like an integer index
        if first.isdigit():
            start_idx = idx
            break

    if start_idx is None:
        # nothing to convert
        return False

    # extract rows from start_idx to end, take col0 as id and col1 as name
    extracted = df.iloc[start_idx:][[0, 1]].copy()
    extracted.columns = ['PatientID', 'PatientName']
    # ensure PatientID is numeric-ish
    extracted['PatientID'] = extracted['PatientID'].str.strip()
    extracted['PatientName'] = extracted['PatientName'].str.replace('\n', ' ').str.strip()

    # create final DataFrame with expected columns
    final = pd.DataFrame({
        'PatientID': extracted['PatientID'],
        'PatientName': extracted['PatientName'],
        'Age': [''] * len(extracted),
        'Gender': [''] * len(extracted),
        'DepartmentID': [''] * len(extracted)
    })

    final.to_csv(cleaned, index=False)
    return True

# Ensure a cleaned patients CSV exists and then load it by default
try:
    converted = convert_patients_csv('patients.csv', 'patients_cleaned.csv')
except Exception:
    converted = False

patients_data = read_csv('patients_cleaned.csv')
doctors_data = read_csv('doctors.csv')
departments_data = read_csv('departments.csv')
equipment_data = read_csv('equipments.csv')
isLoggedIn = False

while True:
    if isLoggedIn == False:
        password = input("Enter Authentic Password: ")
        if password == "6801":
            isLoggedIn = True
        else:
            print("Invalid Password! Try Again")
    else:
        print("\nWelcome to Hospital Management System")
        print("1. Add Patient")
        print("2. Add Doctor")
        print("3. Add Department (1-4)")
        print("4. Generate Patient Report")
        print("5. Generate Doctor Report")
        print("6. Generate Department Report")
        print("7. Add Equipment")
        print("8. Generate Graphical Report Department Equipments")
        print("9. List the Details of Top 3 Maximum and Minimum Salary Employees")
        print("10. Generate Graphical Report of doctors")
        print("11.Exit")

        choice = input("Enter your choice (1-11): ")

        if choice == '1':
            add_patient()
        elif choice == '2':
            add_doctor()
        elif choice == '3':
            add_department()
        elif choice == '4':
            generate_patient_report()
        elif choice == '5':
            generate_doctor_report()
        elif choice == '6':
            generate_department_report()
        elif choice == '7':
            add_equipment()
        elif choice == '8':
            generate_department_equipment_report()
        elif choice == '9':
            generate_top_and_lowest_salaries()
        elif choice == '10':
            generate_doctor_graphical_report()
        elif choice == '11':
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 11.")
