from loguru import logger
from delivery_service.settings import URL_EXCHANGE_RATE
import requests
import time

RESOURSES_URL = dict({
    "exchange_rate_url": URL_EXCHANGE_RATE
})
RETRY_NUM = 3

def fetch_exchange_rate(retries=RETRY_NUM, delay_seconds=1):
    with requests.Session() as session:
        for attempt in range(1, retries + 1):
            logger.info(f"Получение курса валют. Попытка ({attempt}/{retries}).")
            try:
                with session.get(RESOURSES_URL['exchange_rate_url']) as response:
                    response.raise_for_status()
                    logger.info(f"Получение курса валют. Курс успешно получен.")
                    return response.json()
            except Exception as e:
                logger.info(f"Получение курса валют. Попытка завершилась с ошибкой.\n{e!s}")
                if attempt == retries:
                    raise
                time.sleep(delay_seconds * attempt)
