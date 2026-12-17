from django.urls import path
from . import views
from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register('accounts', views.AccountViewSet, basename='account')

urlpatterns = [
    path('income/create/',views.IncomeCreateAPIView.as_view(), name='income_create'),
    path('incomes/', views.IncomeListAPIView.as_view(), name='incomes'),
    path('incomes/<int:pk>/detail/', views.IncomeDetailAPIView.as_view(), name='income_detail'),
    path('incomes/<int:pk>/update/', views.IncomeUpdateAPIView.as_view(), name='income_update'),
    path('incomes/<int:pk>/delete/', views.IncomeDeleteAPIView.as_view(), name='income_delete'),
    path('expense/create/',views.ExpenseCreateAPIView.as_view(), name='expense_create'),
    path('expenses/',views.ExpenseListAPIView.as_view(), name='expenses'),
    path('expenses/<int:pk>/',views.ExpenseDetailAPIView.as_view(), name='expense_detail'),
    path('expenses/<int:pk>/update/',views.ExpenseUpdateAPIView.as_view(),name='expense_update'),
    path('expenses/<int:pk>/delete/',views.ExpenseDeleteAPIView.as_view(), name='expense_delete')

]

urlpatterns += router.urls