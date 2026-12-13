
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("stock-in/", views.stock_in, name="stock_in"),
    path("dispensing/", views.dispensing, name="dispensing"),
    path("transactions/", views.transaction_history, name="transaction_history"),
    path(
        "medicine/<int:medicine_id>/",
        views.medicine_details,
        name="medicine_details"
    ),
]
