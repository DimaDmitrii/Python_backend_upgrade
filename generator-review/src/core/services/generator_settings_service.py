
from src.core.repositories.generator_settings_repository import GeneratorSettingsRepository


class GeneratorSettingsService:

    async def update_settings(id : str, update_params : dict, settingsRep : GeneratorSettingsRepository):
        settings_id = await settingsRep.update_by_id(int(id), update_params)
        return { "settings_id" : settings_id }
