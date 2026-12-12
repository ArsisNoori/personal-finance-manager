from django.contrib import admin
from . import models
# Register your models here.



@admin.register(models.Account)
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

@admin.register(models.IncomeSource)
class IncomeSource(admin.ModelAdmin):
    list_display =('owner', 'name')

    list_filter = ('name', 'owner__username')

    search_fields =('name', 'owner__username')

    ordering = ['-name']


@admin.register(models.Income)
class Income(admin.ModelAdmin):
    list_display = (
        'owner', 
        'source',
        'account',
        'amount',
        'received_at',
        'created_at'
        )
    
    list_filter = (
        'owner__username', 
        'account', 'amount', 
        'received_at'
        )

    search_fields = ('owner__username', 'account', 'amount', 'received_at')
    ordering = ['-created_at']
    
@admin.register(models.Expense)
class Expense(admin.ModelAdmin):
    list_display =(
        'title',
        'owner',
        'account',
        'amount',
        'description',
        'spent_at',
        'created_at'
    )
    list_filter =(
        'title',
        'owner__username',
        'spent_at'
    )
    search_fields = ('owner__username', 'account', 'amount', 'spent_at')
    ordering = ['-created_at']