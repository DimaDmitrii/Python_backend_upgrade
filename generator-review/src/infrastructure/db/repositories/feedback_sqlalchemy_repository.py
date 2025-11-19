from datetime import datetime

from src.core.entities.feedback import Feedback
from src.core.repositories.feedback_repository import FeedbackRepository


class FeedbackSQLAlchemyRepository(FeedbackRepository):

    async def get_by_id(self, id : int) -> Feedback:
        generated_response_data = {
            "id" : id,
            "client_name" : "Захар Иванович",
            "created_at" : datetime(year=2025, month=10, day=12, hour=10, minute=35, second=58, microsecond=20),
            "feedback_text" : "Грозный, гневный, недовольный комментарище!!!!!",
            "feedback_ref" : "htttps://spttth"
        }
        return Feedback(**generated_response_data)

    async def create_new(
            self,
            client_name : str,
            created_at : datetime,
            feedback_text : str,
            feedback_ref : str) -> int:
        generated_response_data = {
            "id" : 1,
            "client_name" : client_name,
            "created_at" : created_at,
            "feedback_text" : feedback_text,
            "feedback_ref" : feedback_ref
        }
        return generated_response_data["id"]
