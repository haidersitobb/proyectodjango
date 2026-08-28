from django.contrib import admin, messages
from django.db import transaction

from .models import NodoServidor, RegistroAuditoria


@admin.register(NodoServidor)
class NodoServidorAdmin(admin.ModelAdmin):

    list_display = (
        'nombre_host',
        'direccion_ip',
        'motor_contenedores',
        'proxy_inverso',
        'en_produccion',
    )

    list_filter = (
        'motor_contenedores',
        'proxy_inverso',
        'en_produccion',
    )

    search_fields = (
        'nombre_host',
        'direccion_ip',
    )

    ordering = ('-fecha_despliegue',)

    actions = (
        'activar_produccion_masiva',
        'poner_en_mantenimiento',
    )

    @admin.action(description="Activar Producción Masiva")
    def activar_produccion_masiva(self, request, queryset):

        cantidad = 0

        with transaction.atomic():
            for servidor in queryset:
                servidor.marcar_como_produccion()

                RegistroAuditoria.objects.create(
                    servidor=servidor,
                    detalles=(
                        "El servidor fue activado en producción "
                        "mediante una acción masiva del administrador."
                    )
                )

                cantidad += 1

        self.message_user(
            request,
            f"{cantidad} nodo(s) marcado(s) como en producción.",
            messages.SUCCESS
        )

    @admin.action(description="Poner en Mantenimiento")
    def poner_en_mantenimiento(self, request, queryset):

        cantidad = 0

        with transaction.atomic():
            for servidor in queryset:
                servidor.marcar_como_mantenimiento()

                RegistroAuditoria.objects.create(
                    servidor=servidor,
                    detalles=(
                        "El servidor fue puesto en mantenimiento "
                        "mediante una acción masiva del administrador."
                    )
                )

                cantidad += 1

        self.message_user(
            request,
            f"{cantidad} nodo(s) puesto(s) en mantenimiento.",
            messages.SUCCESS
        )


@admin.register(RegistroAuditoria)
class RegistroAuditoriaAdmin(admin.ModelAdmin):

    list_display = (
        'servidor',
        'detalles',
        'fecha_evento',
    )

    list_filter = (
        'fecha_evento',
    )

    search_fields = (
        'servidor__nombre_host',
        'servidor__direccion_ip',
        'detalles',
    )

    readonly_fields = (
        'servidor',
        'detalles',
        'fecha_evento',
    )

    ordering = (
        '-fecha_evento',
    )
