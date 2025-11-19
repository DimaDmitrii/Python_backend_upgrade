from pydantic import BaseModel


class User(BaseModel):
    id : int
    email : str
    password : str
    balance : int
    total_generated : int
    pricing_plan_id : int