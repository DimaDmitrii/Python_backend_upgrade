from pydantic import BaseModel

class GeneratedResponse(BaseModel):
    id : int
    user_id : int
    feedback_id : int
    tone_id : int
    ai_response : str
    include_client_name : bool
    include_emoji : bool
    include_greeting : bool
    signature : str
    contact_phone : str
    contact_email : str