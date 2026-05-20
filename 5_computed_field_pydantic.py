from pydantic import BaseModel, EmailStr, computed_field
from typing import List,Dict

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    height: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @computed_field
    @property
    def bmi(self) -> float:
        return round(self.weight / (self.height ** 2), 2)
    

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print(f"BMI: {patient.bmi}")
    print("Data inserted!")


patient_info = {'name':'john doe','age':30, 'email':'simmy@hdfc.com', 'weight':65.5, 'height':1.72, 'allergies':['pollen','dust'], 'contact_details':{'phone':'1234567890'}}
patient1 = Patient(**patient_info)   # (**) called unpacking the dictionary 
insert_patient_data(patient1)
