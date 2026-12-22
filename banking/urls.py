from django.urls import path
from .views import BalanceView, TransferView


urlpatterns = [
    path("balance/<str:account_number>/", BalanceView.as_view()),
    path("transfer/", TransferView.as_view()),
]