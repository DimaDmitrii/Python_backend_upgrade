from fastapi import APIRouter, Depends, Request, status

from src.core.services.generator_settings_service import GeneratorSettingsService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.dependencies import GeneratorSettingsRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/generator_settings',
    tags=['generator_settings'])

@router.get("/update",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Обновить параметры генерации")
async def update_settings(
        request : Request,
        update_params : dict,
        settingsRep : GeneratorSettingsRepositoryDep
    ):
    uid : str = await get_user_id_from(request)
    await GeneratorSettingsService.update_settings(uid, update_params, settingsRep)
