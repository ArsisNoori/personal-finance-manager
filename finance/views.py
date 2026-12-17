from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from .models import Account, Income, Expense
from rest_framework.permissions import IsAuthenticated
from .serializers import AccountSerializer, IncomeSerializer, ExpenseSerializer
from .serializers import with_balance
from rest_framework import viewsets

# Create your views here.

class BaseAccountAPIView:
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]


class AccountViewSet(BaseAccountAPIView, viewsets.ModelViewSet):
    http_method_names = ['get', 'post', 'patch', 'delete', 'head', 'options']
    filterset_fields = ['account_type', 'currency']
    ordering_fields = ['title', 'created_at']

    def get_queryset(self):
        return with_balance(
            Account.objects.filter(owner=self.request.user, is_active=True)
        )

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        obj = self.get_queryset().get(pk=response.data['id'])
        response.data = self.get_serializer(obj).data
        return response

    def perform_destroy(self, instance):
        instance.is_active = False
        instance.save(update_fields=['is_active', 'updated_at'])

class BaseIncomeAPIView:
    serializer_class = IncomeSerializer
    permission_classes = [IsAuthenticated]

class IncomeCreateAPIView(BaseIncomeAPIView, CreateAPIView):
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class IncomeListAPIView(BaseIncomeAPIView, ListAPIView):
    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user).select_related('source', 'account', 'owner')

class IncomeDetailAPIView(BaseIncomeAPIView, RetrieveAPIView):
    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user)

class IncomeUpdateAPIView(BaseIncomeAPIView, UpdateAPIView):
    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user)

class IncomeDeleteAPIView(BaseIncomeAPIView, DestroyAPIView):

    def perform_destroy(self, instance):
        instance.soft_delete()

class BaseExpenseAPIView:
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

class ExpenseCreateAPIView(BaseExpenseAPIView, CreateAPIView):
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class ExpenseListAPIView(BaseExpenseAPIView, ListAPIView):
    def get_queryset(self):
        return Expense.objects.filter(owner=self.request.user).select_related('owner', 'account')

class ExpenseDetailAPIView(BaseExpenseAPIView, RetrieveAPIView):
    def get_queryset(self):
        return Expense.objects.filter(owner=self.request.user)


class ExpenseUpdateAPIView(BaseExpenseAPIView, UpdateAPIView):
    def get_queryset(self):
        return Expense.objects.filter(owner=self.request.user)

class ExpenseDeleteAPIView(BaseExpenseAPIView, DestroyAPIView):
    def perform_destroy(self, instance):
        instance.soft_delete()