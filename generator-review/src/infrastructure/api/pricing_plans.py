from fastapi import APIRouter, status, Depends

from src.core.services.pricing_plan_service import PricingPlanService
from src.infrastructure.dependencies import PricingPlanRepositoryDep


router = APIRouter(
    prefix='/pricing_plans',
    tags=['pricing_plans'])

@router.get("/get_all",
             status_code=status.HTTP_200_OK,
             summary="Получить все существующие тарифы")
async def get_all(pricingRep : PricingPlanRepositoryDep):
    return await PricingPlanService.get_all(pricingRep)