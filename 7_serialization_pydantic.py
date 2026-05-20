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


type(patient1)
print(patient1)

temp = patient1.model_dump_json() 
# model_dump(include=['name', 'exclude'] or exclude={'address':['state']})  we can use include and exclude parameters

print(temp)
type(temp)