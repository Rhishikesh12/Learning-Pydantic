from pydantic import BaseModel

class Patient(BaseModel):
    name: str
    age: int

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Data inserted!")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Data updated!")

patient_info = {'name':'Simmy','age':'30'}

patient1 = Patient(**patient_info)   # (**) called unpacking the dictionary 

insert_patient_data(patient1)
update_patient_data(patient1)




a,b,c = 1,2,3

a,b = b,a

print(a)
print(b)