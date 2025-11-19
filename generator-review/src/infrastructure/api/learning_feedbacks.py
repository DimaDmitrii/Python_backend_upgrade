from fastapi import APIRouter, Depends, Request, status

from src.core.services.learning_feedback_service import LearningFeedbackService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.dependencies import LearningFeedbackRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/learning_feedback',
    tags=['learning_feedback'])

@router.post("/send",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Отправить комментарий по отзыву")
async def send_learning_feedback(
        # request : Request,
        response_id : int,
        text_fragment : str,
        comment : str,
        like_feedback : bool,
        learnDep : LearningFeedbackRepositoryDep
    ):
    # uid = await get_user_id_from(request)
    return await LearningFeedbackService.send_learning_feedback(
        response_id,
        text_fragment,
        comment,
        like_feedback,
        learnDep
    )

@router.post("/set_like_response",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Поставить лайк отзыву")
async def set_like(
        request : Request,
        response_id : int,
        learnDep : LearningFeedbackRepositoryDep
    ):
    await LearningFeedbackService.set_like(response_id, learnDep)

@router.post("/set_dislike_response",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Поставить дизлайк отзыву")
async def set_dislike(
        request : Request,
        response_id : int,
        learnDep : LearningFeedbackRepositoryDep
    ):
    await LearningFeedbackService.set_dislike(response_id, learnDep)
