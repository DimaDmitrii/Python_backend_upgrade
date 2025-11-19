from pydantic import BaseModel

class LearningFeedback(BaseModel):
    id : int
    response_id : int
    text_fragment : str
    comment : str
    like_feedback : bool
