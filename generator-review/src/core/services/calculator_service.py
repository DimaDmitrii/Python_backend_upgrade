
from src.core.entities.pricing_plan import PricingPlan
from src.core.entities.user import User
from src.core.repositories.pricing_plan_repository import PricingPlanRepository
from src.core.repositories.user_repository import UserRepository


class CalculatorService:

    async def calculate_payment(uid : str, responses_num : int, userRep : UserRepository, pricingRep : PricingPlanRepository):
        user : User = await userRep.get_by_id(int(uid))
        pricing_plan : PricingPlan = await pricingRep.get_by_id(user.pricing_plan_id)
        price = pricing_plan.cost_per_generation * responses_num
        return { "result_price" : price }
    
    async def top_up_balance():
        pass
