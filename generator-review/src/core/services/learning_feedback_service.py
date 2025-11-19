from src.core.repositories.learning_feedback_repository import LearningFeedbackRepository


class LearningFeedbackService:

    async def send_learning_feedback(
            response_id : int,
            text_fragment : str,
            comment : str,
            like_feedback : bool,
            learnRep : LearningFeedbackRepository) -> int:
        learning_feedback_id = await learnRep.create_new(
            response_id,
            text_fragment,
            comment,
            like_feedback
        )
        return { "learning_feedback_id" : learning_feedback_id }

    async def set_like(
            response_id : int,
            learnRep : LearningFeedbackRepository):
        await learnRep.set_like(response_id)

    async def set_dislike(
            response_id : int,
            learnRep : LearningFeedbackRepository):
        await learnRep.set_dislike(response_id)
