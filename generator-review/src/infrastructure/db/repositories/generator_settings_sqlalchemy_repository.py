from src.core.entities.generator_settings import GeneratorSettings
from src.core.repositories.generator_settings_repository import GeneratorSettingsRepository


class GeneratorSettingsSQLAlchemyRepository(GeneratorSettingsRepository):
    
    async def get_by_id(self, id : int) -> GeneratorSettings:
        pricing_plan_data = {
            "id" : id,
            "user_id" : 0,
            "include_client_name" : True,
            "include_emoji" : False,
            "include_greeting" : True,
            "tone_id" : 0,
            "business_category" : "Супер милый бизнес",
            "signature" : "Какао ОАО",
            "contact_phone" : "+79998887766",
            "contact_email" : "cacao@mail.com",
        }
        return GeneratorSettings(**pricing_plan_data)
    
    async def get_by_user_id(self, uid : int) -> GeneratorSettings:
        pricing_plan_data = {
            "id" : 0,
            "user_id" : uid,
            "include_client_name" : False,
            "include_emoji" : True,
            "include_greeting" : True,
            "tone_id" : 0,
            "business_category" : "Зоомагазин",
            "signature" : "Котики-Теплые-Животики ОАО",
            "contact_phone" : "+79998887766",
            "contact_email" : "kity@mail.com",
        }
        return GeneratorSettings(**pricing_plan_data)
    
    async def create_new(self, uid : int) -> GeneratorSettings:
        pricing_plan_data = {
            "id" : 0,
            "user_id" : uid,
            "include_client_name" : False,
            "include_emoji" : False,
            "include_greeting" : True,
            "tone_id" : 0,
            "business_category" : "",
            "signature" : "",
            "contact_phone" : "",
            "contact_email" : "",
        }
        return GeneratorSettings(**pricing_plan_data)

    async def update_by_id(self, id : int, params : dict) -> int:

        for key, val in params.items():
            match key:
                case "":
                    pass
        return id
