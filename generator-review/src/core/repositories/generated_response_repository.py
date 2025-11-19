from abc import ABC, abstractmethod
from typing import List

from src.core.entities.generated_response import GeneratedResponse


class GeneratedResponseRepository(ABC):

    @abstractmethod
    async def get_by_id(self, id : int) -> GeneratedResponse:
        pass

    @abstractmethod
    async def get_users_history(self, uid : int) -> List[GeneratedResponse]:
        pass

    @abstractmethod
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
        pass
