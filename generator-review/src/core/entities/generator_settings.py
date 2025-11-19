from pydantic import BaseModel

class GeneratorSettings(BaseModel):
    id : int
    user_id : int
    include_client_name : bool
    include_emoji : bool
    include_greeting : bool
    tone_id : int
    business_category : str
    signature : str
    contact_phone : str
    contact_email : str
