
from django.contrib import admin
from .models import (
    Supplier,
    Medicine,
    StockTransaction,
    DispensingRecord
)

admin.site.register(Supplier)
admin.site.register(Medicine)
admin.site.register(StockTransaction)
admin.site.register(DispensingRecord)
