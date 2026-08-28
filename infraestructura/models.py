from django.db import models


class NodoServidor(models.Model):
    MOTORES_CONTENEDOR = [
        ('docker', 'Docker'),
        ('podman', 'Podman'),
        ('lxc', 'LXC Linux Containers'),
        ('ninguno', 'Sin contenedores'),
    ]

    nombre_host = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Hostname"
    )

    direccion_ip = models.GenericIPAddressField(
        verbose_name="Dirección IP"
    )

    motor_contenedores = models.CharField(
        max_length=20,
        choices=MOTORES_CONTENEDOR,
        default='podman',
        verbose_name="Motor de Contenedores"
    )

    proxy_inverso = models.BooleanField(
        default=True,
        verbose_name="¿Enrutado por Nginx?"
    )

    en_produccion = models.BooleanField(
        default=True,
        verbose_name="Estado Producción"
    )

    fecha_despliegue = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre_host} [{self.direccion_ip}]"

    

    def marcar_como_produccion(self):
        self.en_produccion = True
        self.save(update_fields=['en_produccion'])

    def marcar_como_mantenimiento(self):
        self.en_produccion = False
        self.save(update_fields=['en_produccion'])

    class Meta:
        verbose_name = "Nodo de Servidor"
        verbose_name_plural = "Flota de Servidores"


class RegistroAuditoria(models.Model):
    servidor = models.ForeignKey(
        NodoServidor,
        on_delete=models.CASCADE,
        related_name='auditorias',
        verbose_name="Servidor"
    )

    detalles = models.TextField(
        verbose_name="Detalle del Evento"
    )

    fecha_evento = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Fecha del Evento"
    )

    def __str__(self):
        return f"{self.servidor.nombre_host} - {self.fecha_evento}"

    class Meta:
        verbose_name = "Registro de Auditoría"
        verbose_name_plural = "Registros de Auditoría"
        ordering = ('-fecha_evento',)
