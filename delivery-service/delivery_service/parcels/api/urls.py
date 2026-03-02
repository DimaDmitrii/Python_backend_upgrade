from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ParcelViewSet, ParcelTypeViewSet, RunCalculateDeliveryTaskView

router = DefaultRouter()
router.register(r'parcels', ParcelViewSet, basename='parcel')
router.register(r'parcel-types', ParcelTypeViewSet, basename='parcel-type')

urlpatterns = [
    *router.urls,
    path('tasks/calculate-delivery/', RunCalculateDeliveryTaskView.as_view()),
]
