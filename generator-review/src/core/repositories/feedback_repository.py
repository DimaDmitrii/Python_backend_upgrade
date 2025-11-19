from abc import ABC, abstractmethod
from datetime import datetime
from typing import List

from src.core.entities.feedback import Feedback


class FeedbackRepository(ABC):

    @abstractmethod
    async def get_by_id(self, id : int) -> Feedback:
        pass

    # @abstractmethod
    # async def get_by_user_name

    @abstractmethod
    async def create_new(
            self,
            client_name : str,
            created_at : datetime,
            feedback_text : str,
            feedback_ref : str) -> int:
        pass
