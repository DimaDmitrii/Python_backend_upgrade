from typing import List

from src.core.entities.tone import Tone
from src.core.repositories.tone_repository import ToneRepository


class ToneSQLAlchemyRepository(ToneRepository):
    
    async def get_by_id(self, id : int) -> Tone:
        pricing_plan_data = {
            "id" : id,
            "name" : "Доброжелательный",
        }
        return Tone(**pricing_plan_data)
    
    async def get_all(self) -> List[Tone]:
        pricing_plan_data = [
            {
                "id" : 0,
                "name" : "Доброжелательный",
            },
            {
                "id" : 1,
                "name" : "Доброжелательный",
            },
        ]
        return [Tone(**plan) for plan in pricing_plan_data]
