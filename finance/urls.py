from django.urls import path
from . import views

urlpatterns=[
    path('accounts/',views.AccountListAPIView.as_view(), name='accounts'),
    path('account/create/',views.AccountCreateAPIView.as_view(), name='account_create'),
    path('income/create/',views.IncomeCreateAPIView.as_view(), name='income_create'),
    path('incomes/', views.IncomeListAPIView.as_view(), name='incomes'),
    path('incomes/<int:pk>/detail/', views.IncomeDetailAPIView.as_view(), name='income_detail'),
    path('incomes/<int:pk>/update/', views.IncomeUpdateAPIView.as_view(), name='income_update'),
    path('incomes/<int:pk>/delete/', views.IncomeDeleteAPIView.as_view(), name='income_delete'),
]