from django.test import TestCase


from banking.models import Account
Account.objects.get_or_create(
      account_number="001", defaults={"balance": 120000}
  )
Account.objects.get_or_create(
      account_number="002", defaults={"balance": 45000}
  
)