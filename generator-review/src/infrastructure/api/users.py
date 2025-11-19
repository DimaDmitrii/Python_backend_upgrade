from fastapi import APIRouter, status, Depends, Request

from src.core.services.user_service import UserService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.api.dto.user_login_dto import UserLoginDto
from src.infrastructure.api.dto.user_reg_dto import UserRegDto
from src.infrastructure.dependencies import PricingPlanRepositoryDep, UserRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/user',
    tags=['user'])

@router.post("/login",
             status_code=status.HTTP_200_OK,
             summary="Аутентификация пользователя")
async def login(creditials : UserLoginDto, userRep : UserRepositoryDep):
    return await UserService.login(
        creditials.login,
        creditials.password, 
        userRep = userRep)

@router.post("/registration",
             status_code=status.HTTP_200_OK,
             summary="Регистрация пользователя")
async def registration(creditials : UserRegDto, userRep : UserRepositoryDep):
    return await UserService.registration(
        email = creditials.email, 
        password = creditials.password,
        balance = creditials.balance,
        total_generated = creditials.total_generated,
        pricing_plan_id = creditials.pricing_plan_id,
        userRep = userRep)

@router.get("/pricing_plan",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Возвращает информацию о текущем тарифе пользователя",)
async def get_users_pricing_plan(request : Request, userRep : UserRepositoryDep, pricingRep : PricingPlanRepositoryDep):
    uid = await get_user_id_from(request)
    return await UserService.get_pricing_plan(
        uid, 
        userRep,
        pricingRep)

@router.get("/email",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Возвращает информацию о email пользователя")
async def get_users_email(request : Request, userRep : UserRepositoryDep):
    uid = await get_user_id_from(request)
    return await UserService.get_email(
        uid,
        userRep
    )

@router.post("/email",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Устанавливает email пользователя")
async def set_users_email(email : str, request : Request, userRep : UserRepositoryDep):
    uid = await get_user_id_from(request)
    return await UserService.set_email(
        uid,
        email,
        userRep
    )

@router.get("/balance",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Возвращает информацию о балансе пользователя")
async def get_users_balance(request : Request, userRep : UserRepositoryDep):
    uid = await get_user_id_from(request)
    return await UserService.get_balance(
        uid,
        userRep
    )

