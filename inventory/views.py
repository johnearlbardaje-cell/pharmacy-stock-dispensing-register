
from datetime import timedelta

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.utils import timezone

from .models import Medicine, Supplier, StockTransaction
from .services import add_stock, dispense_medicine


@login_required
def dashboard(request):
    search = request.GET.get("search", "")
    category = request.GET.get("category", "")

    medicines = Medicine.objects.all()

    if search:
        medicines = medicines.filter(
            medicine_name__icontains=search
        )

    if category:
        medicines = medicines.filter(
            category__icontains=category
        )

    suppliers = Supplier.objects.all()
    transactions = StockTransaction.objects.all()

    categories = Medicine.objects.values_list(
        "category", flat=True
    ).distinct()

    today = timezone.localdate()
    expiration_limit = today + timedelta(days=30)

    expiring_medicines = Medicine.objects.filter(
        expiration_date__lte=expiration_limit
    ).order_by("expiration_date")

    context = {
        "medicines": medicines,
        "suppliers": suppliers,
        "transactions": transactions,
        "search": search,
        "category": category,
        "categories": categories,
        "expiring_medicines": expiring_medicines,
        "today": today,
    }

    return render(request, "inventory/dashboard.html", context)


@login_required
def stock_in(request):
    if request.method == "POST":
        try:
            add_stock(
                medicine_id=request.POST.get("medicine"),
                quantity=int(request.POST.get("quantity")),
                user=request.user,
                remarks=request.POST.get("remarks", "")
            )
            messages.success(request, "Stock added successfully!")
            return redirect("stock_in")

        except (ValidationError, ValueError, Medicine.DoesNotExist) as error:
            messages.error(request, str(error))

    medicines = Medicine.objects.all()

    return render(request, "inventory/stock_in.html", {
        "medicines": medicines
    })


@login_required
def dispensing(request):
    if request.method == "POST":
        try:
            dispense_medicine(
                medicine_id=request.POST.get("medicine"),
                customer_name=request.POST.get("customer_name"),
                quantity=int(request.POST.get("quantity")),
                user=request.user
            )
            messages.success(request, "Medicine dispensed successfully!")
            return redirect("dispensing")

        except (ValidationError, ValueError, Medicine.DoesNotExist) as error:
            messages.error(request, str(error))

    medicines = Medicine.objects.all()

    return render(request, "inventory/dispensing.html", {
        "medicines": medicines
    })


@login_required
def transaction_history(request):
    transactions = StockTransaction.objects.select_related(
        "medicine", "recorded_by"
    ).order_by("-transaction_date")

    return render(request, "inventory/transaction_history.html", {
        "transactions": transactions
    })
@login_required
def medicine_details(request, medicine_id):
    medicine = get_object_or_404(Medicine, id=medicine_id)

    return render(request, "inventory/medicine_details.html", {
        "medicine": medicine
    })