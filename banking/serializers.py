from rest_framework import serializers

class TransferSerializer(serializers.Serializer):

    source = serializers.CharField(max_length=20)

    destination = serializers.CharField(max_length=20)

    amount = serializers.DecimalField(

        max_digits=12, decimal_places=2, min_value=0.01

    )