from pydantic import BaseModel

class InputCustomer(BaseModel):
    full_name: str
    email: str
    phone_number: str
    customer_type: str