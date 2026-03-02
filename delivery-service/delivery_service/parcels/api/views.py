import uuid
from loguru import logger
from rest_framework import status
from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework.exceptions import MethodNotAllowed
from parcels.api.serializers import ParcelCreateSerializer, ParcelListSerializer, ParcelListRequestSerializer, ParcelDeleteSerializer, ParcelTypeSerializer
from parcels.api.pagination import ParcelsPagePagination
from parcels.models import Parcel, ParcelType
from parcels.tasks import calculate_delivery_costs


class ParcelViewSet(ModelViewSet):
    permission_classes = [AllowAny]
    queryset = Parcel.objects.select_related('type').order_by('id')
    http_method_names = ['get', 'post', 'delete']
    pagination_class = ParcelsPagePagination

    def get_queryset(self):
        '''
        Благодаря такой фильтрации пользователь сможет взаимодействовать
        только с собственными посылками.
        '''
        return self.queryset.filter(
            session_key=self.request.session.session_key
        )

    def get_serializer_class(self):
        match self.action:
            case "create":
                return ParcelCreateSerializer
            case "retrieve":
                return ParcelListSerializer
            case "list":
                return ParcelListSerializer
            case "delete":
                return ParcelDeleteSerializer
            case _:
                raise MethodNotAllowed(self.request.method)

    def perform_create(self, serializer):
        serializer.save(
            session_key=self.request.session.session_key
        )
    
    def create(self, request, *args, **kwargs):
        '''
        Переопределение базового create метода для возвращения только id
        созданного объекта, а не нового объекта целиком
        '''
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        logger.info(
            "Пользователь с session={} зарегистрировал посылку с id={}", 
            request.session.session_key[:8],
            serializer.data["id"]
        )
        
        headers = self.get_success_headers(serializer.data)
        return Response(serializer.data['id'], status=status.HTTP_201_CREATED, headers=headers)

    def list(self, request, *args, **kwargs):
        '''
        Переопределение базового list метода для использования фильтров
        '''
        qs = self.get_queryset()

        # Блок валидации указанных параметров запроса
        query_params = ParcelListRequestSerializer(data=request.query_params)
        query_params.is_valid(raise_exception=True)
        delivery_cost = query_params.validated_data.get("filter_delivery_cost_calculated")
        parcel_type = query_params.validated_data.get("filter_parcel_type")

        # Блок фильтрации, если в запросе указаны фильтры
        if delivery_cost is not None and delivery_cost is True:
            qs = qs.filter( delivery_cost_rub__isnull=False )
            logger.info("Применён фильтр. Оставлены посылки с рассчитанными ценами доставки.")
        elif delivery_cost is not None and delivery_cost is False:
            qs = qs.filter( delivery_cost_rub__isnull=True )
            logger.info("Применён фильтр. Оставлены посылки с не рассчитанными ценами доставки.")

        if parcel_type is not None:
            qs = qs.filter( type__name=parcel_type )
            logger.info("Применён фильтр. Оставлены посылки с полем type.name={}.", parcel_type)

        # Дальше стандартные процедуры метода mixins.ListModelMixin.list()
        #  Не использую super().list() так как тогда вместо qs будет использован
        #  стандартный get_queryset().
        qs = self.filter_queryset(qs)
        logger.info("Итого: найдено {} посылок.", len(qs))
        page = self.paginate_queryset(qs)
        if page is not None:
            logger.info("Используется постраничный вывод списка посылок.")
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        serializer = self.get_serializer(qs, many=True)
        return Response(serializer.data)

class ParcelTypeViewSet(ModelViewSet):
    http_method_names = ["get"]
    queryset = ParcelType.objects.all()
    
    def get_serializer_class(self):
        return ParcelTypeSerializer

class RunCalculateDeliveryTaskView(APIView):

    def post(self, *args, **kwargs):
        request_id = uuid.uuid4().hex[:8]
        with logger.contextualize(request_id=request_id):
            calculate_delivery_costs()

            return Response(
                {"status": "success"},
                status=status.HTTP_202_ACCEPTED
            )
