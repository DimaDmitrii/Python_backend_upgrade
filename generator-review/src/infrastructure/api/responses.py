from fastapi import APIRouter, Depends, Request, status

from src.infrastructure.api.api_features import limiter
from src.core.services.response_service import ResponseService
from src.core.services.tone_service import ToneService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.api.dto.feedback_dto import FeedbackDto
from src.infrastructure.dependencies import AIModelRepositoryDep, FeedbackRepositoryDep, GeneratedResponseRepositoryDep, GeneratorSettingsRepositoryDep, ToneRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/response',
    tags=['response'])

@router.get("/generate",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Сгенерировать отзыв")
# @limiter.limit("10 per 20 seconds")
async def generate_response(
        request : Request,
        feedback : FeedbackDto,
        settingsRep : GeneratorSettingsRepositoryDep,
        feedbackRep : FeedbackRepositoryDep,
        ai_modelRep : AIModelRepositoryDep,
        responseRep : GeneratedResponseRepositoryDep
    ):
    uid = await get_user_id_from(request)
    return await ResponseService.generate_response(
        uid = uid,
        client_name = feedback.client_name,
        created_at = feedback.created_at,
        feedback_text = feedback.feedback_text,
        feedback_ref = feedback.feedback_ref,
        settingsRep = settingsRep,
        feedbackRep = feedbackRep,
        ai_modelRep = ai_modelRep,
        responseRep = responseRep
    )

@router.get("/get_tones",
             status_code=status.HTTP_200_OK,
             summary="Возвращает перечень доступных тонов")
async def get_tones(toneRep : ToneRepositoryDep):
    return await ToneService.get_all(toneRep)
