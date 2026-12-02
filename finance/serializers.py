from rest_framework import serializers
from . models import Account
class AccountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Account
        fields = ['owner', 'title', 'account_type', 'currncy', ]
        read_only_fields = ['owner']
