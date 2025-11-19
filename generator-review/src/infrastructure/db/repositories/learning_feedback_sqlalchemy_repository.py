from src.core.entities.learning_feedback import LearningFeedback
from src.core.repositories.learning_feedback_repository import LearningFeedbackRepository


class LearningFeedbackSQLAlchemyRepository(LearningFeedbackRepository):

    async def get_by_id(self, id : int) -> LearningFeedback:
        learning_feedback_data = {
            "id" : id,
            "response_id" : 0,
            "text_fragment" : "Выделенный фрагмент текста",
            "comment" : "Напиши этот фрагмент по-другому",
            "like_feedback" : True
        }
        return LearningFeedback(**learning_feedback_data)

    async def get_by_response_id(self, response_id : int) -> LearningFeedback:
        learning_feedback_data = {
            "id" : 0,
            "response_id" : response_id,
            "text_fragment" : "Выделенный фрагмент текста",
            "comment" : "Напиши этот фрагмент по-другому",
            "like_feedback" : True
        }
        return LearningFeedback(**learning_feedback_data)

    async def create_new(
            self,
            response_id : int,
            text_fragment : str,
            comment : str,
            like_feedback : bool) -> int:
        learning_feedback_data = {
            "id" : 0,
            "response_id" : response_id,
            "text_fragment" : text_fragment,
            "comment" : comment,
            "like_feedback" : like_feedback
        }
        return LearningFeedback(**learning_feedback_data)

    async def set_like(self, response_id : int) -> int:
        learning_feedback_id = 0
        return learning_feedback_id

    async def set_dislike(self, response_id : int) -> int:
        learning_feedback_id = 0
        return learning_feedback_id
