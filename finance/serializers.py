from django.db.models import DecimalField, F, OuterRef, Subquery, Sum, Value
from django.db.models.functions import Coalesce
from rest_framework import serializers
from . models import Account, Income, Expense


BALANCE_FIELD = DecimalField(max_digits=18, decimal_places=2)


def with_balance(queryset):
    """Add `total_income`, `total_expense` and `balance` annotations to accounts."""
    zero = Value(0, output_field=BALANCE_FIELD)
    incomes = (
        Income.objects.filter(account=OuterRef('pk'))
        .values('account')
        .annotate(total=Sum('amount'))
        .values('total')
    )
    expenses = (
        Expense.objects.filter(account=OuterRef('pk'))
        .values('account')
        .annotate(total=Sum('amount'))
        .values('total')
    )
    return queryset.annotate(
        total_income=Coalesce(Subquery(incomes, output_field=BALANCE_FIELD), zero),
        total_expense=Coalesce(Subquery(expenses, output_field=BALANCE_FIELD), zero),
    ).annotate(
        balance=F('initial_balance') + F('total_income') - F('total_expense')
    )


class AccountSerializer(serializers.ModelSerializer):
    balance = serializers.DecimalField(max_digits=18, decimal_places=2, read_only=True)
    IMMUTABLE_FIELDS = ('initial_balance', 'currency', 'account_type')

    class Meta:
        model = Account
        fields = [
            'id', 'title', 'account_type', 'currency', 'initial_balance',
            'balance', 'is_active', 'created_at', 'updated_at' 

            ]
        read_only_fields = ['id', 'balance', 'created_at', 'updated_at']

    def validate_title(self, value):
        value = value.strip()
        request = self.context.get('request')
        if request is None:
            return value
        qs = Account.objects.filter(
            owner=request.user, title__iexact=value
        )
        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)
        if qs.exists():
            raise serializers.ValidationError('حسابی با این نام ساخته ای')
        return value

    def validate_initial_balance(self, value):
        if value < 0:
            raise serializers.ValidationError("موجودی اولیه نمی تواند منفی باشد. ")
        return value


    def validate(self, attrs):
        if self.instance:
            for name in self.IMMUTABLE_FIELDS:
                if name in attrs and attrs[name] != getattr(self.instance, name):
                    raise serializers.ValidationError({name: 'این فیلد بعد از ساخت حساب قابل تغییر نیست.'})
        return attrs

    

class IncomeSerializer(serializers.ModelSerializer):

    owner_username = serializers.CharField(source='owner.username', read_only=True)
    source_name = serializers.CharField(source='source.name', read_only=True)
    class Meta:
        model = Income
        fields = ['owner', 'owner_username', 'source', 'source_name', 'account', 'amount', 'received_at', 'description', 'created_at']
        read_only_fields = ['created_at', 'owner']

    def validate_account(self, value):
        user = self.context['request'].user
        if not value.is_active:
            raise serializers.ValidationError('این حساب غیر فعال هست. ')
        if value.owner != user:
            raise serializers.ValidationError('این حساب متعلق به شما نیست. ')
        return value

    def validate_source(self, value):
        user = self.context['request'].user
        if not value.is_active:
            raise serializers.ValidationError('منبع غیر فعال هست. ')
        if value.owner != user:
            raise serializers.ValidationError('این منبع متعلق به شما نیست. ')
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError('مبلغ باید بیشتر از صفر باشد. ')
        return value

    def validate_description(self, value):
        if len(value) > 200:
            raise serializers.ValidationError('توضیحات نمی‌تواند بیشتر از ۲۰۰ کاراکتر باشد.')
        return value


    def validate(self, attrs):
        account = attrs.get('account')
        source = attrs.get('source')
        if self.instance is not None:
            account = account or self.instance.account
            source = source or self.instance.source
        user = self.context['request'].user
        if (account and account.owner != user) or (source and source.owner != user):
            raise serializers.ValidationError('اطلاعات متعلق به شما نیست.')
        return attrs

class ExpenseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Expense

        fields =['title', 'owner', 'account', 'amount', 'description', 'spent_at', 'created_at']
        read_only_fields = ['owner', 'created_at']

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError('مبلغ باید بیشتر صفر باشد. ')
        return value

    def validate_account(self, value):
        user = self.context['request'].user

        if value.owner != user:
            raise serializers.ValidationError('این حساب متعلق به شما نیست. ')
        if not value.is_active:
            raise serializers.ValidationError('این حساب غیر فعال هست. ')
        return value