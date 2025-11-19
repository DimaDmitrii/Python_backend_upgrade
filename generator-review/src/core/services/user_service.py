from src.core.entities.user import User
from src.core.repositories.pricing_plan_repository import PricingPlanRepository
from src.core.repositories.user_repository import UserRepository
from src.infrastructure.security.security import Security

class UserService:

    async def login(
            login : str,
            password : str,
            userRep : UserRepository):
        user : User = await userRep.get_by_email(login)
        if user is not None and user.password == password:
            token = Security.create_access_token(uid=str(user.id))
            return { "access_token" : token }
        else:
            raise

    async def registration(
            email : str, 
            password : str, 
            balance : int, 
            total_generated : int, 
            pricing_plan_id : int,
            userRep : UserRepository):
        # Валидация регистрационных данных пользователя????
        user : User = await userRep.create_user(
            email = email,
            password = password,
            balance = int(balance),
            total_generated = int(total_generated), 
            pricing_plan_id = int(pricing_plan_id))
        if user is not None:
            token = Security.create_access_token(uid=str(user.id))
            return { "access_token" : token }
        else:
            raise
    
    async def get_pricing_plan(
            uid : str,
            userRep : UserRepository,
            pricingRep : PricingPlanRepository):
        user : User = await userRep.get_by_id(uid)
        return await pricingRep.get_by_id(user.id)
    
    async def get_email(
            uid : str,
            userRep : UserRepository):
        user : User = await userRep.get_by_id(uid)
        if user is not None:
            return { "email" : user.email }
        else:
            raise
    
    async def set_email(
            uid : str,
            new_email : str,
            userRep : UserRepository):
        user_id : int = await userRep.renew_email(int(uid), new_email)
        return await { "entity_id" : user_id }

    async def get_balance(
            uid : str,
            userRep : UserRepository):
        user : User = await userRep.get_by_id(int(uid))
        return { "balance" : user.balance }

    async def get_total_generated(
            uid : str,
            userRep : UserRepository):
        user : User = await userRep.get_by_id(int(uid))
        return { "total_generated" : user.total_generated }
