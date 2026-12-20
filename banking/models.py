from django.db import models

# Create your models here

class Account(models.Model):
     account_number = models.CharField(max_length=20, unique=True)
     balance = models.DecimalField(max_digits=12, decimal_places=2)

     def __str__(self):
         return self.account_number


class Transfer(models.Model):
     source = models.ForeignKey(
         Account, on_delete=models.PROTECT, related_name="sent_transfers"
     )
     destination = models.ForeignKey(
         Account, on_delete=models.PROTECT, related_name="received_transfers"
     )
     amount = models.DecimalField(max_digits=12, decimal_places=2)
     idempotency_key = models.CharField(max_length=100, unique=True)
     created_at = models.DateTimeField(auto_now_add=True)