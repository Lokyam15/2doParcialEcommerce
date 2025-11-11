from datetime import date, timedelta
from django.db import transaction
from .models import Credito, Cuota

from dateutil.relativedelta import relativedelta    

def _delta_for(periodicidad):
    return {"DIARIO": relativedelta(days=1),
            "QUINCENAL": relativedelta(days=15),
            "MENSUAL": relativedelta(months=1)}[periodicidad]

def generar_cronograma(credito: Credito, primer_vencimiento: date):
    venc = primer_vencimiento
    paso = _delta_for(credito.periodicidad)
    monto_cuota = (credito.monto / credito.cuotas).quantize(credito.monto.as_tuple())
    with transaction.atomic():
        Cuota.objects.filter(credito=credito).delete()
        for n in range(1, credito.cuotas + 1):
            Cuota.objects.create(
                credito=credito, numero=n, fecha_vencimiento=venc, monto=monto_cuota
            )
            venc = venc + paso

