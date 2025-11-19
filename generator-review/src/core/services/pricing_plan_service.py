from typing import List
from src.core.entities.pricing_plan import PricingPlan
from src.core.repositories.pricing_plan_repository import PricingPlanRepository


class PricingPlanService:

    async def get_all(pricingRep : PricingPlanRepository):
        pricing_plans : List[PricingPlan] = await pricingRep.get_all()
        return { "pricing_plans" : pricing_plans }
