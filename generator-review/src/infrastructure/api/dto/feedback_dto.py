from datetime import datetime
from pydantic import BaseModel


class FeedbackDto(BaseModel):
    client_name : str
    created_at : datetime
    feedback_text : str
    feedback_ref : str
