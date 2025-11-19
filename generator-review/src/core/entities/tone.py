from pydantic import BaseModel

class Tone(BaseModel):
    id : int
    name : str