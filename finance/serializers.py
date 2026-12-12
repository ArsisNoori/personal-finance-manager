from rest_framework import serializers
from . models import Account, Income, Expense


class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['owner', 'title', 'account_type', 'currency', ]
        read_only_fields = ['owner']

    def validate_title(self, value):
        user = self.context['request'].user
        if Account.objects.filter(owner = user, title=value).exists():
            raise serializers.ValidationError('این عنوان قبلا ثبت شده هست. ')
        return value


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
            raise serializers.ValidationError('این منبع متعلق به شما نسیت. ')
        return value

    def validate_amount(self, value):
        if value <= 0:
            raise serializers.ValidationError('مبلغ باید بیشتر از صفر باشد. ')
        return value

    def validate_description(self, value):
        if len(value) < 200:
            raise serializers.ValidationError('توضیحات نمی‌تواند بیشتر از ۲۰۰ کاراکتر باشد.')
        return value


    def validate(self, attrs):
        account = attrs.get('account', getattr(self.instance.account, None))
        source = attrs.get('source', getattr(self.instance.source, None))
        user = self.context['request'].user
        if account.owner != user or source.owner != user:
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