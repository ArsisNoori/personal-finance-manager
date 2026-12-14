from django.db.models import F
from django.db import transaction
from .models import Account
from rest_framework.exceptions import ValidationError

def increase_balance(account, amount):
    with transaction.atomic():
        if amount <= 0:
            raise ValidationError('مبلغ باید بیشتر از صفر باشد. ')
        updated = Account.objects.filter(pk=account.pk).update(balance=F('balance') + amount)
        if updated == 0:
            raise Account.DoesNotExist('حساب موردنظر پیدا نشد.')

def decrease_balance(account, amount):
    with transaction.atomic():
        if amount <= 0:
            raise ValidationError('مبلغ باید بیشتر از صفر باشد. ')
        updated = Account.objects.filter(pk=account.pk, balance__gte=amount).update(balance=F('balance') - amount)
        if updated == 0:
            raise ValidationError('موجودی کافی نیست. ')

    