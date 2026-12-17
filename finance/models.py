from django.db import models
from django.conf import settings
from django.utils import timezone
from django.db.models import Q
# Create your models here.
class ActiveManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(deleted_at__isnull=True)

class SoftDeleteModel(models.Model):
    deleted_at = models.DateTimeField(blank=True, null=True)
    objects = ActiveManager()
    all_objects = models.Manager()
    class Meta:
        abstract = True

    def soft_delete(self):
        self.deleted_at = timezone.now()
        self.save(update_fields=['deleted_at'])




class Account(models.Model):
    class AccountType(models.TextChoices):
        BANK = 'BANK',          'Bank'
        CASH = 'CASH',          'Cash'
        SAVINGS = 'SAVINGS', 'Savings'

    class Currency(models.TextChoices):
        USD = 'USD', 'US Dollar'
        EUR = 'EUR', 'Euro'
        AZN = 'AZN', 'Azerbaijan Manat'
        IRR = 'IRR', 'Iranian Rial'

    owner = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name='accounts')
    title = models.CharField(max_length=100)
    initial_balance = models.DecimalField(max_digits=15, decimal_places=2, default=0)
    account_type = models.CharField(max_length=20,choices=AccountType.choices)
    currency = models.CharField(max_length=3,choices=Currency.choices)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['title']
        constraints = [
            models.UniqueConstraint(
                fields=('owner', 'title'),name='unique_owner_account_title'
            ),
            models.CheckConstraint(
                condition=Q(initial_balance__gte=0),
                name= 'account_initial_balance_gte_0'
            ),
        ]
        

    def __str__(self): 
        return f'{self.title} - {self.currency}'

class IncomeSource(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
          on_delete=models.CASCADE,
            related_name= 'income_sources'
            )
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['name', 'owner'],name='unique_owner_income_source_name'
            )
        ]

    def __str__(self):
        return f'{self.owner.get_username()} - {self.name}'

class Income(SoftDeleteModel):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='incomes')
    source = models.ForeignKey(IncomeSource, on_delete=models.PROTECT, related_name='incomes')
    account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name='incomes')
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    received_at = models.DateTimeField()
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.source.name} - {self.amount}'

class Expense(SoftDeleteModel):
    title = models.CharField(max_length=150)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='expenses')
    account = models.ForeignKey(Account, on_delete=models.PROTECT, related_name='expenses')
    amount = models.DecimalField(max_digits=15, decimal_places=2)
    description = models.CharField(max_length=250)
    spent_at = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.title} - {self.amount} - {self.owner}'