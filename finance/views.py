from django.shortcuts import render
from django.db.models import QuerySet
from rest_framework.generics import ListAPIView, CreateAPIView, RetrieveAPIView, UpdateAPIView, DestroyAPIView
from . models import Account, Income, Expense
from rest_framework .response import Response
from rest_framework import status
from django.db import transaction
from rest_framework.permissions import IsAuthenticated
from .serializers import AccountSerializer, IncomeSerializer, ExpenseSerializer
from .services import decrease_balance
# Create your views here.

class BaseAccountAPIView:
    serializer_class = AccountSerializer
    permission_classes = [IsAuthenticated]

class AccountListAPIView(BaseAccountAPIView,ListAPIView):

    def get_queryset(self):
        return Account.objects.filter(owner=self.request.user)
         
class AccountCreateAPIView(BaseAccountAPIView, CreateAPIView):
    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
    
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
    def get_queryset(self):
        return Income.objects.filter(owner=self.request.user)


class BaseExpenseAPIView:
    serializer_class = ExpenseSerializer
    permission_classes = [IsAuthenticated]

class ExpenseCreateAPIView(BaseExpenseAPIView, CreateAPIView):
    def perform_create(self, serializer):
        with transaction.atomic():
            expense = serializer.save(owner=self.request.user)
            decrease_balance(expense.account, expense.amount)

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
    def get_queryset(self):
        return Expense.objects.filter(owner=self.request.user)