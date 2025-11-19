from typing import List

from src.core.entities.tone import Tone
from src.core.repositories.tone_repository import ToneRepository


class ToneService:

    async def get_all(toneRep : ToneRepository):
        tones : List[Tone] = await toneRep.get_all()
        return { "tones" : tones }
