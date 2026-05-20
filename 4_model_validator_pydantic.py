from pydantic import BaseModel, EmailStr,model_validator
from typing import List,Dict

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age > 60 and 'emergency' not in model.contact_details:
            raise ValueError('Patients older than 60 must have an emergency contact')
        return model


def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print("Data inserted!")


patient_info = {'name':'john doe','age':70, 'email':'simmy@hdfc.com', 'weight':70.5, 'allergies':['pollen','dust'], 'contact_details':{'phone':'1234567890','emergency':'5425411258'}}

patient1 = Patient(**patient_info)   # (**) called unpacking the dictionary 

insert_patient_data(patient1)


# ---------------------------------------------------------------------------- #
#                                     Notes                                    #
# ---------------------------------------------------------------------------- #

# Combine multiple fields in model using @model_validator, dependent fields. age dependent on weight or contact details.