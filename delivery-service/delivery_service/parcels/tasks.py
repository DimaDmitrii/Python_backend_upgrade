from celery import shared_task
from django.db import transaction
from django.db.models import F
from django.core.cache import cache
from parcels.models import Parcel
from common.external_requests import fetch_exchange_rate
from loguru import logger
import datetime

BATCH_SIZE = 1000

@shared_task
def calculate_delivery_costs():
    timestamp = datetime.datetime.now()
    logger.info(f"Задача calculate_delivery_costs {timestamp} (1/3). Запущена периодическая задача по вычислению стоимостей доставки.")

    exchange_rate = check_in_cache()
    if exchange_rate is None:
        logger.error(f"Задача calculate_delivery_costs {timestamp} (2/3). Курс USD не получен (cache пуст и fetch_exchange_rate упал). Завершаю задачу.")
        return {"status": "failed", "reason": "no_exchange_rate"}
    logger.info(f"Задача calculate_delivery_costs {timestamp} (2/3). Получен обменный курс = {exchange_rate}.")

    parcels_handled = 0
    while True:
        with transaction.atomic():
            ids = list(
                Parcel.objects
                    .select_for_update(skip_locked=True)
                    .filter(delivery_cost_rub__isnull=True)
                    .order_by('id')
                    .values_list('id', flat=True)[:BATCH_SIZE]
            )

            parcels_handled += len(ids)
            if not ids:
                break

            Parcel.objects.filter(id__in=ids).update(
                delivery_cost_rub=(F('weight') * 0.5 + F('declared_value_usd') * 0.01) * exchange_rate
            )
    logger.info(f"Задача calculate_delivery_costs {timestamp} (3/3). Завершено. Обработано {parcels_handled} посылок.")

def check_in_cache():
    result = cache.get('usd_rate')

    if result is None:
        logger.info(f"Не удалось получить курс USD из кэша. Запрашиваю внешний ресурс.")
        try:
            hour = 60 * 60
            data = fetch_exchange_rate() # rub per usd
            result = data["Valute"]["USD"]["Value"]
            cache.set("usd_rate", result, timeout=hour)
        except Exception as e:
            logger.exception(f"Не удалось получить курс USD: {e!s}")
            return None

    return result
