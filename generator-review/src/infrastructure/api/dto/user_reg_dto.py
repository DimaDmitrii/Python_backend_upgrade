from pydantic import BaseModel

class UserRegDto(BaseModel):
    email : str
    password : str
    balance : int
    total_generated : int
    pricing_plan_id : int
