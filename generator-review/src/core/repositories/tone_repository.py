from abc import ABC, abstractmethod
from typing import List

from src.core.entities.tone import Tone


class ToneRepository(ABC):

    @abstractmethod
    async def get_by_id(self, id : int) -> Tone:
        pass

    @abstractmethod
    async def get_all(self) -> List[Tone]:
        pass
