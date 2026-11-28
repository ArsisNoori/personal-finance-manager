from django.db import models
from django.conf import settings
# Create your models here.

class Account(models.Model):
    class AccountType(models.TextChoices):
        BANK = 'BANK',          'Bank',
        CASH = 'CASH',          'Cash',
        SAVEINGS = 'SAVEINGS',  'Saveings'

    class Currency(models.TextChoices):
        USD = 'USD', 'US Dollar',
        EUR = 'EUR', 'Euro',
        AZN = 'AZN', 'Azerbaijan Manat',
        IRR = 'IRR', 'Iranian Rial'
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
          on_delete=models.CASCADE,
          related_name='accounts'
          )
    title = models.CharField(max_length=100)

    account_type = models.CharField(
        max_length=20,
        choices=AccountType.choices
        )
    currncy = models.CharField(
        max_length=3,
        choices=Currency.choices
        )
    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self): 
        return self.title