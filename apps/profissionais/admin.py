
from django.contrib import admin

from apps.profissionais.models import Profissional


@admin.register(Profissional)
class ProfissionalAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "nome_social",
        "profissao",
        "contato",
        "criado_em",
    )

    search_fields = (
        "nome_social",
        "profissao",
        "contato",
    )

    list_filter = ("profissao",)
