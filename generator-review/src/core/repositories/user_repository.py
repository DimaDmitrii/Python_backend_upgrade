from abc import ABC, abstractmethod

from src.core.entities.pricing_plan import PricingPlan
from src.core.entities.user import User

class UserRepository(ABC):

    @abstractmethod
    async def get_by_id(uid : int) -> User:
        pass

    @abstractmethod
    async def get_by_email(email : str) -> User:
        pass

    @abstractmethod
    async def create_user(
        email : str,
        password : str,
        balance : int,
        total_generated : int,
        pricing_plan : PricingPlan
    ):
        pass

    @abstractmethod
    async def renew_email(uid : int, email : str) -> int:
        pass
