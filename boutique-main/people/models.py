from django.db import models
from django.conf import settings

GENERO = (
    ("MASCULINO","MASCULINO"),
    ("FEMENINO","FEMENINO"),
    ("NB","NB"),
    ("PREFIERE_NO_DECIR","PREFIERE_NO_DECIR"),
)

TIPO_PERSONA = (
    ("CLIENTE","CLIENTE"),
    ("EMPLEADO","EMPLEADO"),
    ("PROVEEDOR","PROVEEDOR"),
)

ESTADO = (("ACTIVO","ACTIVO"),("INACTIVO","INACTIVO"))

class Persona(models.Model):
    usuario = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    nombres = models.CharField(max_length=120)
    apellidos = models.CharField(max_length=120, blank=True, default="")
    email = models.EmailField(blank=True, null=True)
    telefono = models.CharField(max_length=30, blank=True, default="")
    genero = models.CharField(max_length=20, choices=GENERO, default="PREFIERE_NO_DECIR")
    tipo = models.CharField(max_length=12, choices=TIPO_PERSONA, default="CLIENTE")
    estado = models.CharField(max_length=8, choices=ESTADO, default="ACTIVO")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "persona"

    def __str__(self): return f"{self.nombres} {self.apellidos}".strip()

class Direccion(models.Model):
    persona = models.ForeignKey(Persona, on_delete=models.CASCADE, related_name="direcciones")
    zona = models.CharField(max_length=120, blank=True, default="")
    calle = models.CharField(max_length=160, blank=True, default="")
    numero = models.CharField(max_length=40, blank=True, default="")
    referencia = models.CharField(max_length=200, blank=True, default="")
    lat = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    lng = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    principal = models.BooleanField(default=False)
    estado = models.CharField(max_length=8, choices=ESTADO, default="ACTIVO")
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "direccion"
