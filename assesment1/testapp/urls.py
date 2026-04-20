
from rest_framework.routers import DefaultRouter
from .views import DatasetViewSet, DataElementViewSet

router = DefaultRouter()
router.register(r'datasets', DatasetViewSet)
router.register(r'elements', DataElementViewSet)

urlpatterns = router.urls