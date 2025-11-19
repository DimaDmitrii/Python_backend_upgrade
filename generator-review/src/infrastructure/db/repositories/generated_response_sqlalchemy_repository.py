from typing import List
from src.core.entities.generated_response import GeneratedResponse
from src.core.repositories.generated_response_repository import GeneratedResponseRepository


class GeneratedResponseSQLAlchemyRepository(GeneratedResponseRepository):

    async def get_by_id(self, id : int) -> GeneratedResponse:
        generated_response_data = {
            "id" : id,
            "user_id" : 0,
            "feedback_id" : 0,
            "tone_id" : 0,
            "ai_response" : "Прозения просим",
            "include_client_name" : True,
            "include_emoji" : True,
            "include_greeting" : True,
            "signature" : "Компания мышек",
            "contact_phone" : "+79998887766",
            "contact_email" : "email@mail.com"
        }
        return GeneratedResponse(**generated_response_data)

    async def get_users_history(self, uid : int) -> List[GeneratedResponse]:
        generated_response_data = [
            {
                "id" : 0,
                "user_id" : uid,
                "feedback_id" : 0,
                "tone_id" : 0,
                "ai_response" : "Прозения просим",
                "include_client_name" : True,
                "include_emoji" : True,
                "include_greeting" : True,
                "signature" : "Компания мышек",
                "contact_phone" : "+79998887766",
                "contact_email" : "email@mail.com"
            },
            {
                "id" : 1,
                "user_id" : uid,
                "feedback_id" : 1,
                "tone_id" : 0,
                "ai_response" : "Прозения просим",
                "include_client_name" : True,
                "include_emoji" : True,
                "include_greeting" : True,
                "signature" : "Компания мышек",
                "contact_phone" : "+79998887766",
                "contact_email" : "email@mail.com"
            },
        ]
        return [GeneratedResponse(**response) for response in generated_response_data]

    async def create_new(
            self,
            user_id : int,
            feedback_id : int,
            tone_id : int,
            ai_response : str,
            include_client_name : bool,
            include_emoji : bool,
            include_greeting : bool,
            signature : str,
            contact_phone : str,
            contact_email : str) -> int:
        generated_response_data = {
            "id" : 0,
            "user_id" : user_id,
            "feedback_id" : feedback_id,
            "tone_id" : tone_id,
            "ai_response" : ai_response,
            "include_client_name" : include_client_name,
            "include_emoji" : include_emoji,
            "include_greeting" : include_greeting,
            "signature" : signature,
            "contact_phone" : contact_phone,
            "contact_email" : contact_email
        }
        return GeneratedResponse(**generated_response_data)
