from src.core.entities.user import User
from src.core.repositories.user_repository import UserRepository


class UserSQLAlchemyRepository(UserRepository):
    
    async def get_by_email(self, email : str) -> User:
        user_data = {
            "id": 1,
            "email" : email,
            "password" : "test",
            "balance" : 0,
            "total_generated" : 0,
            "pricing_plan_id" : 0,
        }
        return User(**user_data)
    
    async def get_by_id(self, id : int) -> User:
        user_data = {
            "id": id,
            "email" : "test",
            "password" : "test",
            "balance" : 0,
            "total_generated" : 0,
            "pricing_plan_id" : 0,
        }
        return User(**user_data)
    
    async def create_user(
            self,
            email : str, 
            password : str, 
            pricing_plan : int, 
            balance : int = 0, 
            total_generated : int = 0):
        user_data = {
            "id": 0,
            "email" : email,
            "password" : password,
            "balance" : balance,
            "total_generated" : total_generated,
            "pricing_plan_id" : pricing_plan,
        }
        return User(**user_data)
    
    async def renew_email(
            uid : int,
            email : str,
            userRep : UserRepository) -> int:
        return await userRep.renew_email(email)
