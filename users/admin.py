from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

# Register your models here.

User = get_user_model()


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    actions = ['active_user', 'deactivate_users']
    
    def has_delete_permission(self, request, obj = None):
            return False
    
    @admin.action(description='Activate selected users')
    def activate_user(self, request, queryset):
            queryset.update(is_active=True)
    
    @admin.action(description='Deactivate selected users')
    def deactivate_users(self, reqyest, queryset):
            queryset.update(is_active=False)
    ordering = ('email',)

    list_display = ('email', 'first_name', 'last_name', 'is_staff')
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'password1', 'password2'),
        }),
    )
    search_fields = ('email', 'first_name', 'last_name')
