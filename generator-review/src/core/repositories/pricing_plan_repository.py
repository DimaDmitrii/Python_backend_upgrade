from abc import ABC, abstractmethod
from typing import List

from src.core.entities.pricing_plan import PricingPlan


class PricingPlanRepository(ABC):

    @abstractmethod
    async def get_by_id(id : int) -> PricingPlan:
        pass

    @abstractmethod
    async def get_all() -> List[PricingPlan]:
        pass
