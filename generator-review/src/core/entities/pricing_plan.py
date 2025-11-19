from pydantic import BaseModel


class PricingPlan(BaseModel):
    id : int
    info : str
    cost_one_time : float
    cost_per_generation : float
    cost_per_period : float
    period_duration_s : int
