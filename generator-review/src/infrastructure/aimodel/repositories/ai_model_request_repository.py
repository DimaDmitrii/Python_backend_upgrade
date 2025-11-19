
from src.core.repositories.ai_model_repository import AIModelRepository


class AIModelRequestRepository(AIModelRepository):

    async def generate_response_for_feedback(self, text : str) -> str:
        return f"Спсибо вам за ваш отзыв, ваше мнение важно для нас: \"{text}\", чего и вам желаем. \n\tС уважением, Организация."
