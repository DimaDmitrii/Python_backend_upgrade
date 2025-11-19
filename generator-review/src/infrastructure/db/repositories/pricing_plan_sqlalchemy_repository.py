from typing import List
from src.core.entities.pricing_plan import PricingPlan
from src.core.repositories.pricing_plan_repository import PricingPlanRepository


class PricingPlanSQLAlchemyRepository(PricingPlanRepository):
    
    async def get_by_id(self, id : int) -> PricingPlan:
        pricing_plan_data = {
            "id" : id,
            "info" : "Описание тарифа",
            "cost_one_time" : 0,
            "cost_per_generation" : 4,
            "cost_per_period" : 0,
            "period_duration_s" : 0
        }
        return PricingPlan(**pricing_plan_data)
    
    async def get_all(self) -> List[PricingPlan]:
        pricing_plan_data = [
            {
                "id" : 0,
                "info" : "Описание тарифа",
                "cost_one_time" : 0,
                "cost_per_generation" : 4,
                "cost_per_period" : 0,
                "period_duration_s" : 0
            },
            {
                "id" : 1,
                "info" : "Описание другого тарифа",
                "cost_one_time" : 0,
                "cost_per_generation" : 4,
                "cost_per_period" : 0,
                "period_duration_s" : 0
            },
        ]
        return [PricingPlan(**plan) for plan in pricing_plan_data]
