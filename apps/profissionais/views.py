
from rest_framework.viewsets import ModelViewSet

from apps.profissionais.models import Profissional
from apps.profissionais.serializers import ProfissionalSerializer


class ProfissionalViewSet(ModelViewSet):
    queryset = Profissional.objects.all()
    serializer_class = ProfissionalSerializer
