from django.apps import AppConfig


class BankingConfig(AppConfig):
    name = 'banking'












# #
#  curl -X POST http://127.0.0.1:8000/api/transfer/ \
#    -H "Content-Type: application/json" \
#    -H "X-API-Key: fortress-123" \
#    -H "Idempotency-Key: transfer-demo-001" \
#    -d '{"source":"001","destination":"002","amount":"200000.00"}'