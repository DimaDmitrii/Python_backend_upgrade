from abc import ABC, abstractmethod

from src.core.entities.generator_settings import GeneratorSettings


class GeneratorSettingsRepository(ABC):

    @abstractmethod
    async def get_by_id(self, id : int) -> GeneratorSettings:
        pass

    @abstractmethod
    async def get_by_user_id(self, uid : int) -> GeneratorSettings:
        pass

    @abstractmethod
    async def create_new(self, uid : int) -> GeneratorSettings:
        pass

    @abstractmethod
    async def update_by_id(self, id : int, params : dict) -> int:
        pass
