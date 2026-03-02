class EnsureSessionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        if request.session.is_empty():
            request.session.create()
        
        return self.get_response(request)


import time
import uuid
from loguru import logger
from django.utils.timezone import now

DEFAULT_SKIP_PATH_PREFIXES = ("/static/", "/media/")

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request, *args, **kwds):
        # Пропуск статики/медиа
        if request.path.startswith(DEFAULT_SKIP_PATH_PREFIXES):
            return self.get_response(request)

        request_id = uuid.uuid4().hex[:8]
        request.request_id = request_id
        start = time.perf_counter()

        session = request.session.session_key[:8]
        method = request.method
        path = request.get_full_path()
        protocol = request.META.get("SERVER_PROTOCOL")

        with logger.contextualize(request_id=request_id):

            logger.info("Начало обработки запроса. Пользователь session_id={}", session)
            logger.info(
                '"{} {} {}"',
                method,
                path,
                protocol
            )

            try:
                response = self.get_response(request)
            except Exception:
                duration_ms = round((time.perf_counter() - start) * 1000, 2)
                logger.exception("Обработка запроса завершилась с ошибкой | время {}", duration_ms)
                raise

            duration = round((time.perf_counter() - start) * 1000, 2)

            logger.info(
                "Конец обработки запроса | статус {} | время {} ms",
                response.status_code,
                duration,
            )

            response["X-Request-Id"] = request_id
            return response
