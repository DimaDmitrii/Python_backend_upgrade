from abc import ABC, abstractmethod


class AIModelRepository(ABC):

    @abstractmethod
    async def generate_response_for_feedback(self, text : str) -> str:
        pass
