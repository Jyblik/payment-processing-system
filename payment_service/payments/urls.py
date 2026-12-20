from rest_framework.routers import DefaultRouter

from .views import PaymentAPI

router = DefaultRouter()
router.register("payments", PaymentAPI, basename="payments")

urlpatterns = router.urls