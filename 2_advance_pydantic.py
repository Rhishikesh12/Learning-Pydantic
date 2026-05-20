from pydantic import BaseModel,Field,EmailStr
from typing import List,Dict,Optional,Annotated



class Patient(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50,title="Patient Name", description="Name of the patient", example="John Doe")]
    age: Annotated[int,Field(gt=0,lt=120)]
    email: EmailStr
    weight: float = Field(gt=0,strict=True)
    married: Optional[bool] = False
    allergies: Optional[List[str]] = None
    contact_details: Dict[str, str]

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print("Data inserted!")

def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print("Data updated!")

patient_info = {'name':'Simmy','age':'30', 'email':'simmy@example.com', 'weight':70.5, 'allergies':['pollen','dust'], 'contact_details':{'phone':'1234567890'}}

patient1 = Patient(**patient_info)   # (**) called unpacking the dictionary 

insert_patient_data(patient1)
update_patient_data(patient1)


# ---------------------------------------------------------------------------- #
#                                     Notes                                    #
# ---------------------------------------------------------------------------- #

# typing module support both 3.8 and modern versions of python. you can use generic types like list,dict for type hinting.

# Field for Data validation

# Annoted and Field modules are used for displaying MetaData