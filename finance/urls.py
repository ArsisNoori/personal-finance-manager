from django.urls import path
from . import views

urlpatterns=[
    path('accounts/',views.AccountListAPIView.as_view(), name='accounts'),
    path('account/create/',views.AccountCreateAPIView.as_view(), name='account_create'),
    path('income/create/',views.IncomeCreateAPIView.as_view(), name='income_create'),
    path('incomes/', views.IncomeListAPIView.as_view(), name='incomes'),
    path('income_detail/<int:pk>/', views.IncomeDetailAPIView.as_view(), name='income_detail')
]