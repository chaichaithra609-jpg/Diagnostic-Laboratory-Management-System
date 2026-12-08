from django.core.management.base import BaseCommand
from laboratory.models import Patient, Doctor, LaboratoryTest

class Command(BaseCommand):
    help = "Create fictional demonstration doctors, patients and laboratory tests."

    def handle(self, *args, **options):
        doctors = [
            ("Dr. Aravind Rao", "Pathology"), ("Dr. Meera Nair", "Microbiology"),
            ("Dr. Kiran Shetty", "Biochemistry"), ("Dr. Ananya Das", "Hematology"),
            ("Dr. Vivek Menon", "General Medicine"),
        ]
        for name, spec in doctors:
            Doctor.objects.get_or_create(full_name=name, defaults={"specialization": spec, "phone": "9000000000"})
        tests = [
            ("Complete Blood Count (CBC)", "Blood cell count", 499, "Blood"),
            ("Fasting Blood Glucose", "Fasting glucose level", 150, "Blood"),
            ("Postprandial Blood Glucose", "Post-meal glucose level", 150, "Blood"),
            ("HbA1c", "Average blood glucose estimate", 450, "Blood"),
            ("Lipid Profile", "Cholesterol and triglycerides", 650, "Blood"),
            ("Liver Function Test", "Liver enzyme panel", 700, "Blood"),
            ("Kidney Function Test", "Renal function panel", 650, "Blood"),
            ("Thyroid Profile", "T3, T4 and TSH", 550, "Blood"),
            ("Urine Routine", "Routine urine examination", 180, "Urine"),
            ("Urine Culture", "Urine culture test", 600, "Urine"),
            ("Vitamin D", "Vitamin D level", 900, "Blood"),
            ("Vitamin B12", "Vitamin B12 level", 750, "Blood"),
            ("ESR", "Erythrocyte sedimentation rate", 180, "Blood"),
            ("CRP", "C-reactive protein", 500, "Blood"),
            ("Blood Grouping", "ABO and Rh typing", 200, "Blood"),
            ("Serum Calcium", "Calcium level", 250, "Blood"),
            ("Serum Uric Acid", "Uric acid level", 250, "Blood"),
            ("Electrolytes", "Sodium and potassium", 400, "Blood"),
            ("Stool Routine", "Routine stool examination", 220, "Stool"),
            ("Peripheral Smear", "Blood film examination", 300, "Blood"),
        ]
        for name, desc, price, sample in tests:
            LaboratoryTest.objects.get_or_create(name=name, defaults={
                "description": desc, "price": price, "sample_type": sample, "is_active": True
            })
        patient_data = [
            ("Aarav Sharma", 24, "Male", "A+", "9000000001"),
            ("Diya Patel", 31, "Female", "B+", "9000000002"),
            ("Ishaan Kumar", 28, "Male", "O+", "9000000003"),
            ("Anaya Reddy", 35, "Female", "AB+", "9000000004"),
            ("Vivaan Nair", 42, "Male", "A-", "9000000005"),
            ("Meera Joshi", 26, "Female", "O-", "9000000006"),
            ("Arjun Rao", 39, "Male", "B-", "9000000007"),
            ("Saanvi Das", 22, "Female", "A+", "9000000008"),
            ("Kabir Shah", 47, "Male", "AB-", "9000000009"),
            ("Aadhya Menon", 30, "Female", "B+", "9000000010"),
            ("Reyansh Gupta", 33, "Male", "O+", "9000000011"),
            ("Ira Kulkarni", 29, "Female", "A-", "9000000012"),
            ("Advait Iyer", 51, "Male", "B+", "9000000013"),
            ("Myra Fernandes", 37, "Female", "O-", "9000000014"),
            ("Vihaan Bhat", 44, "Male", "A+", "9000000015"),
            ("Sara Thomas", 25, "Female", "AB+", "9000000016"),
            ("Rohan Verma", 56, "Male", "B-", "9000000017"),
            ("Tara Kapoor", 41, "Female", "O+", "9000000018"),
            ("Neil D'Souza", 32, "Male", "A-", "9000000019"),
            ("Kiara Pillai", 27, "Female", "AB-", "9000000020"),
        ]
        for name, age, gender, blood, phone in patient_data:
            Patient.objects.get_or_create(full_name=name, defaults={
                "age": age, "gender": gender, "phone": phone,
                "email": "", "address": "Demo address - fictional record",
                "blood_group": blood, "emergency_contact_name": "Demo Contact",
                "emergency_contact_number": phone, "allergies": "None known (demo)"
            })
        self.stdout.write(self.style.SUCCESS("Created 5 doctors, 20 patients and 20 laboratory tests (fictional demo data)."))
