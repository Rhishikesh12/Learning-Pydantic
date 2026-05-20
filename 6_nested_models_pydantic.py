from pydantic import BaseModel,field_validator

class Address(BaseModel):
    city: str
    state: str
    pin: str

    @field_validator('city','state', mode="after")
    @classmethod
    def transform_city(cls, value):
        return value.title()

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address: Address


address_dict = {'city':'mumbai', 'state': 'maharashtra', 'pin':'400055'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Rhishikesh', 'gender': 'male', 'age':24, 'address': address1}

patient1 = Patient(**patient_dict)

print(patient1)
print(patient1.name)
print(patient1.address.pin)
print(patient1.address.city)


# ----------------------------------- Notes ---------------------------------- #

# Better and organised related data
# reusability, readbility, validation