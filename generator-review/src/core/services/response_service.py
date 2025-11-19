

from datetime import datetime
from typing import List
from src.core.entities.feedback import Feedback
from src.core.entities.generated_response import GeneratedResponse
from src.core.entities.generator_settings import GeneratorSettings
from src.core.repositories.ai_model_repository import AIModelRepository
from src.core.repositories.feedback_repository import FeedbackRepository
from src.core.repositories.generated_response_repository import GeneratedResponseRepository
from src.core.repositories.generator_settings_repository import GeneratorSettingsRepository


class ResponseService:

    async def generate_response(
            uid : str,
            client_name : str,
            created_at : datetime,
            feedback_text : str,
            feedback_ref : str,
            settingsRep : GeneratorSettingsRepository,
            feedbackRep : FeedbackRepository,
            ai_modelRep : AIModelRepository,
            responseRep : GeneratedResponseRepository):
        settings : GeneratorSettings = await settingsRep.get_by_user_id(int(uid))
        feedback : Feedback = await feedbackRep.create_new(
            client_name = client_name,
            created_at = created_at,
            feedback_text = feedback_text,
            feedback_ref = feedback_ref)
        # Обращение к ИИ модели, получение ai_response
        ai_response : str = await ai_modelRep.generate_response_for_feedback(feedback_text)
        generated_response : GeneratedResponse= await responseRep.create_new(
            int(uid),
            feedback_id = feedback.id,
            tone_id = settings.tone_id,
            ai_response = ai_response,
            include_client_name = settings.include_client_name,
            include_emoji = settings.include_emoji,
            include_greeting = settings.include_greeting,
            signature = settings.signature,
            contact_phone = settings.contact_phone,
            contact_email = settings.contact_email)
        return { "response_id" : generated_response, "response_text" : ai_response }
    
    async def get_responses_history(uid : str, responseRep : GeneratedResponseRepository):
        history : List[GeneratedResponse] = await responseRep.get_users_history(int(uid))
        return { "history" : history }
