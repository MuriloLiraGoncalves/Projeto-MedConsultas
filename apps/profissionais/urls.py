
from rest_framework.routers import DefaultRouter

from apps.profissionais.views import ProfissionalViewSet


router = DefaultRouter()
router.register(
    r"profissionais",
    ProfissionalViewSet,
    basename="profissional",
)

urlpatterns = router.urls
