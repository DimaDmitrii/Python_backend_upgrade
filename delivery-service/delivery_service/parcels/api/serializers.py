from rest_framework import serializers, exceptions
from parcels.models import Parcel, ParcelType
from loguru import logger


class ParcelTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParcelType
        fields = (
            'id',
            'name',
        )

class ParcelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parcel
        fields = (
            'id',
            'name',
            'weight',
            'type',
            'declared_value_usd',
        )
        read_only_fields = ('id', 'delivery_cost_rub')

    def validate_weight(self, value):
        if value <= 0:
            logger.error("Ошибка валидации. Вес должен быть > 0.")
            raise serializers.ValidationError("Weight must be > 0")
        return value
    
    def validate_declared_value_usd(self, value):
        if value <= 0:
            logger.error("Ошибка валидации. Стоимость должна быть > 0.")
            raise serializers.ValidationError("Parcel's value in usd must be > 0")
        return value

class ParcelListRequestSerializer(serializers.Serializer):
    filter_delivery_cost_calculated = serializers.BooleanField(required=False, allow_null=True)
    filter_parcel_type = serializers.CharField(required=False)

    def validate_filter_parcel_type(self, value):
        exists =  ParcelType.objects.filter(name__iexact=value).exists()
        if not exists:
            logger.error("Ошибка валидации. Неизвестный тип посылки.")
            raise serializers.ValidationError("Inputed parcel's type is unknown.")
        return value

class ParcelListSerializer(serializers.ModelSerializer):
    type = ParcelTypeSerializer(read_only=True)
    delivery_cost_rub = serializers.SerializerMethodField()

    class Meta:
        model = Parcel
        fields = (
            'id',
            'name',
            'weight',
            'declared_value_usd',    
            'type',
            'delivery_cost_rub',
            'session_key',
            'created_at',
        )
        read_only_fields = fields
    
    def get_delivery_cost_rub(self, obj):
        if obj.delivery_cost_rub is None:
            return "Не рассчитано"
        return obj.delivery_cost_rub

class ParcelDeleteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parcel
        fields = (
            'id',
            'name',
            'weight',
            'declared_value_usd',    
            'type',
            'delivery_cost_rub',
            'session_key',
            'created_at',
        )

    def get_delivery_cost_rub(self, obj):
        if obj.delivery_cost_rub is None:
            logger.error("Ошибка валидации. Возможно удаление посылки только без рассчитанной стоимости доставки.")
            raise exceptions.PermissionDenied("Method forbidden. It's acceptable to delete parcels with out delivery cost only!")
        return obj.delivery_cost_rub
