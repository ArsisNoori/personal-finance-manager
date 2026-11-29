from django.contrib import admin
from . import models
# Register your models here.

from django.contrib import admin
from .models import Account


@admin.register(Account)
class AccountAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'owner',
        'account_type',
        'currency',
        'is_active',
        'created_at',
    )

    list_filter = ('account_type', 'currency', 'is_active')
    search_fields = ('title', 'owner__username')
    ordering = ('-created_at',)
