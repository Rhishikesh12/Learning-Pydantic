from pydantic import BaseModel, EmailStr,field_validator
from typing import List,Dict

class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool = False
    allergies: List[str]
    contact_details: Dict[str, str]

    @field_validator('email', mode='after')
    @classmethod
    def email_validator(cls,value):
        valid_domains = ['hdfc.com', 'sbi.com', 'icici.com']
        domain = value.split('@')[-1]
        if domain not in valid_domains:
            raise ValueError(f"Email domain must be one of {valid_domains}")
        return value
    
    @field_validator('name','email', mode='after')
    @classmethod
    def name_transformer(cls,value):
        return value.title()  # Convert name to title case (e.g., "john doe" -> "John Doe")

def insert_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.married)
    print(patient.email)
    print("Data inserted!")


patient_info = {'name':'john doe','age':30, 'email':'hummy@hdfc.com', 'weight':70.5, 'allergies':['pollen','dust'], 'contact_details':{'phone':'1234567890'}}

patient1 = Patient(**patient_info)   # (**) called unpacking the dictionary 

insert_patient_data(patient1)



# ---------------------------------------------------------------------------- #
#                                     Notes                                    #
# ---------------------------------------------------------------------------- #

# @field_validator is used for validating the data and it can be used for both validation and transformation of data. you can have multiple validators for a single field.
# @field_validator works in two modes: before and after. pre validators are executed before the standard validation and post validators are executed after the standard validation. you can specify the mode using the 'mode' parameter in the @field_validator decorator. by default, it is set to 'post'.

