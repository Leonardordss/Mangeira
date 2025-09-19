from .views import *
from rest_framework.routers import DefaultRouter

router = DefaultRouter()

router.register(r'products',ProductView)
router.register(r'pieces',PieceView)
router.register(r'requests',RequestView)
router.register(r'creditcardinfos',CreditCardInfoView)

urlpatterns = router.urls