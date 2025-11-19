from datetime import datetime
from pydantic import BaseModel

class Feedback(BaseModel):
    id : int
    client_name : str
    created_at : datetime
    feedback  : str
    feedback_ref : str
