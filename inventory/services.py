
from django.db import transaction
from django.core.exceptions import ValidationError

from .models import Medicine, StockTransaction, DispensingRecord


@transaction.atomic
def add_stock(medicine_id, quantity, user, remarks=""):
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    medicine = Medicine.objects.select_for_update().get(
        id=medicine_id
    )

    medicine.quantity += quantity
    medicine.save(update_fields=["quantity"])

    StockTransaction.objects.create(
        medicine=medicine,
        transaction_type="IN",
        quantity=quantity,
        recorded_by=user,
        remarks=remarks
    )

    return medicine


@transaction.atomic
def dispense_medicine(medicine_id, customer_name, quantity, user):
    if quantity <= 0:
        raise ValidationError("Quantity must be greater than zero.")

    medicine = Medicine.objects.select_for_update().get(
        id=medicine_id
    )

    if medicine.quantity < quantity:
        raise ValidationError("Not enough stock available.")

    total = medicine.unit_price * quantity

    medicine.quantity -= quantity
    medicine.save(update_fields=["quantity"])

    record = DispensingRecord.objects.create(
        medicine=medicine,
        customer_name=customer_name,
        quantity_dispensed=quantity,
        total_amount=total,
        dispensed_by=user
    )

    StockTransaction.objects.create(
        medicine=medicine,
        transaction_type="OUT",
        quantity=quantity,
        recorded_by=user,
        remarks=f"Dispensed to {customer_name}"
    )

    return record
