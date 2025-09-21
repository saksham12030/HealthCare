import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def test_healthcare_api():
    # 1. Register user
    print("1. Testing User Registration...")
    register_data = {
        "name": "Test User",
        "email": "test@example.com",
        "username": "testuser",
        "password": "TestPassword123!",
        "password_confirm": "TestPassword123!"
    }
    
    response = requests.post(f"{BASE_URL}/auth/register/", json=register_data)
    print(f"Registration Status: {response.status_code}")
    
    if response.status_code == 201:
        tokens = response.json()['tokens']
        access_token = tokens['access']
        print("Registration successful!")
        
        # Headers for authenticated requests
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # 2. Create Patient
        print("\n2. Testing Patient Creation...")
        patient_data = {
            "name": "Test Patient",
            "email": "patient@test.com",
            "phone": "1234567890",
            "address": "Test Address",
            "date_of_birth": "1990-01-01",
            "gender": "M",
            "medical_history": "Test medical history"
        }
        
        response = requests.post(f"{BASE_URL}/patients/", json=patient_data, headers=headers)
        print(f"Patient Creation Status: {response.status_code}")
        
        if response.status_code == 201:
            patient_id = response.json()['patient']['id']
            print(f"Patient created with ID: {patient_id}")
            
            # 3. Create Doctor
            print("\n3. Testing Doctor Creation...")
            doctor_data = {
                "name": "Test Doctor",
                "email": "doctor@test.com",
                "phone": "9876543210",
                "specialization": "GENERAL",
                "license_number": "TEST12345",
                "years_of_experience": 5
            }
            
            response = requests.post(f"{BASE_URL}/doctors/", json=doctor_data, headers=headers)
            print(f"Doctor Creation Status: {response.status_code}")
            
            if response.status_code == 201:
                doctor_id = response.json()['doctor']['id']
                print(f"Doctor created with ID: {doctor_id}")
                
                # 4. Create Mapping
                print("\n4. Testing Patient-Doctor Mapping...")
                mapping_data = {
                    "patient": patient_id,
                    "doctor": doctor_id,
                    "notes": "Test mapping"
                }
                
                response = requests.post(f"{BASE_URL}/mappings/", json=mapping_data, headers=headers)
                print(f"Mapping Creation Status: {response.status_code}")
                
                # 5. Get All Patients
                print("\n5. Testing Get Patients...")
                response = requests.get(f"{BASE_URL}/patients/list/", headers=headers)
                print(f"Get Patients Status: {response.status_code}")
                print(f"Number of patients: {len(response.json()['patients'])}")
                
                print("\nAll tests completed successfully!")
            else:
                print("Doctor creation failed:", response.text)
        else:
            print("Patient creation failed:", response.text)
    else:
        print("Registration failed:", response.text)

if __name__ == "__main__":
    test_healthcare_api()