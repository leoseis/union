from django.shortcuts import render
 
from django.db import transaction
from django.shortcuts import get_object_or_404
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Account, Transfer
from .permissions import HasFortressAPIKey
from .serializers import TransferSerializer
from .throttles import TenPerTenSecondsThrottle


class BalanceView(APIView):
    permission_classes = [HasFortressAPIKey]
    throttle_classes = [TenPerTenSecondsThrottle]
    def get(self, request, account_number):
        account = get_object_or_404(
            Account, account_number=account_number
        )
        return Response({
            "account": account.account_number,
            "balance": str(account.balance),
            "currency": "NGN"
        })

    
class TransferView(APIView):
    permission_classes = [HasFortressAPIKey]
    throttle_classes = [TenPerTenSecondsThrottle]
    def post(self, request):
        serializer = TransferSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        source_number = serializer.validated_data["source"]
        destination_number = serializer.validated_data["destination"]
        amount = serializer.validated_data["amount"]
        key = request.headers.get("Idempotency-Key")
        if not key:
            return Response(
                {"error": "Idempotency-Key header is required."},
                status=status.HTTP_400_BAD_REQUEST
            )
        previous = Transfer.objects.filter(idempotency_key=key).first()
        if previous:
            return Response({
                "status": "done",
                "amount": str(previous.amount),
                "message": "This request was already processed."
            }, status=status.HTTP_200_OK)
        with transaction.atomic():
            source = get_object_or_404(
                Account.objects.select_for_update(),
                account_number=source_number
            )
            destination = get_object_or_404(
                Account.objects.select_for_update(),
                account_number=destination_number
            )
            if source.pk == destination.pk:
                return Response(
                    {"error": "Source and destination must be different."},
                    status=status.HTTP_400_BAD_REQUEST
                )
            if source.balance < amount:
                return Response(
                    {"error": "Insufficient funds."},
                    status=status.HTTP_400_BAD_REQUEST
                )
            source.balance -= amount
            destination.balance += amount
            source.save()
            destination.save()
            Transfer.objects.create(
                source=source,
                destination=destination,
                amount=amount,
                idempotency_key=key
            )
        return Response(
            {"status": "done", "amount": str(amount)},
            status=status.HTTP_201_CREATED
        )