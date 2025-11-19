from fastapi import APIRouter, Depends, Request, status

from src.core.services.calculator_service import CalculatorService
from src.infrastructure.api.api_features import get_user_id_from
from src.infrastructure.dependencies import PricingPlanRepositoryDep, UserRepositoryDep
from src.infrastructure.security.security import Security

router = APIRouter(
    prefix='/user/balance',
    tags=['user_balance'])

@router.post("/calculate_by_responses_num",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Вычислить сумму оплаты")
async def calculate_payment(
        request : Request,
        responses_num : int,
        userRep : UserRepositoryDep,
        pricingRep : PricingPlanRepositoryDep):
    uid : str = await get_user_id_from(request)
    return await CalculatorService.calculate_payment(
        uid,
        responses_num,
        userRep,
        pricingRep
    )

@router.post("/top_up_balance",
             status_code=status.HTTP_200_OK,
             dependencies=[Depends(Security.access_token_required)],
             summary="Вычислить сумму оплаты")
async def top_up_balance(
        way_of_top_up : str, # Способ оплаты
        summ : int,
        payment_details : str # Реквизиты
    ):
    pass