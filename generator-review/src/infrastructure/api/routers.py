from .users import router as router_users
from .users_balance import router as router_users_balance
from .responses import router as router_responses
from .responses_history import router as router_responses_history
from .learning_feedbacks import router as router_learning_feedbacks
from .pricing_plans import router as router_pricing_plans
from .generator_settings import router as router_generator_settings

all_routers = [
    router_users,
    router_users_balance,
    router_responses,
    router_responses_history,
    router_learning_feedbacks,
    router_pricing_plans,
    router_generator_settings
]
