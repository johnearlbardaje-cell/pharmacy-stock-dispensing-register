
from django.db import models
from django.contrib.auth.models import User


class Supplier(models.Model):
    supplier_name = models.CharField(max_length=150)
    contact_number = models.CharField(max_length=20)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.supplier_name


class Medicine(models.Model):
    medicine_name = models.CharField(max_length=150)
    category = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=0)
    expiration_date = models.DateField()
    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        related_name="medicines"
    )

    def __str__(self):
        return self.medicine_name


class StockTransaction(models.Model):
    TRANSACTION_TYPES = [
        ("IN", "Stock In"),
        ("OUT", "Stock Out"),
    ]

    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT)
    transaction_type = models.CharField(max_length=3, choices=TRANSACTION_TYPES)
    quantity = models.PositiveIntegerField()
    transaction_date = models.DateTimeField(auto_now_add=True)
    recorded_by = models.ForeignKey(User, on_delete=models.PROTECT)
    remarks = models.TextField(blank=True)

    def __str__(self):
        return f"{self.medicine} - {self.transaction_type}"


class DispensingRecord(models.Model):
    medicine = models.ForeignKey(Medicine, on_delete=models.PROTECT)
    customer_name = models.CharField(max_length=150)
    quantity_dispensed = models.PositiveIntegerField()
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    dispensing_date = models.DateTimeField(auto_now_add=True)
    dispensed_by = models.ForeignKey(User, on_delete=models.PROTECT)

    def __str__(self):
        return f"{self.customer_name} - {self.medicine}"
