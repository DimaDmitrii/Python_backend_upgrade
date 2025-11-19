from abc import ABC, abstractmethod

from src.core.entities.learning_feedback import LearningFeedback


class LearningFeedbackRepository(ABC):

    @abstractmethod
    async def get_by_id(self, id : int) -> LearningFeedback:
        pass

    @abstractmethod
    async def get_by_response_id(self, response_id : int) -> LearningFeedback:
        pass

    @abstractmethod
    async def create_new(
            self,
            response_id : int,
            text_fragment : str,
            comment : str,
            like_feedback : bool) -> int:
        pass

    @abstractmethod
    async def set_like(self, response_id : int) -> int:
        pass

    @abstractmethod
    async def set_dislike(self, response_id : int) -> int:
        pass
