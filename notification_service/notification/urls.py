from rest_framework.routers import DefaultRouter
from .views import NotificationAPI

router = DefaultRouter()
router.register('notificate', NotificationAPI, basename='notificate')


urlpatterns = router.urls