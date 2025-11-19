from fastapi import APIRouter, Depends, Request, status

from src.core.services.response_service import ResponseService
from src.core.services.user_service import UserService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.dependencies import GeneratedResponseRepositoryDep, UserRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/response/history',
    tags=['responses_history'])

@router.get("/",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Получить историю генераций для пользователя")
async def get_responses_history(
        request : Request,
        responseRep : GeneratedResponseRepositoryDep
    ):
    uid : str = await get_user_id_from(request)
    return await ResponseService.get_responses_history(
        uid,
        responseRep
    )

@router.get("/num_generated_responses",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Получить количество использованных генераций для пользователя")
async def get_responses_num(
        request : Request,
        userRep : UserRepositoryDep
    ):
    uid : str = await get_user_id_from(request)
    return await UserService.get_total_generated(
        uid,
        userRep
    )

@router.get("/export_to_xls",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Получить историю генераций для пользователя в формате excel")
async def get_responses_num(
        request : Request,):
    uid : str = await get_user_id_from(request)
    pass
