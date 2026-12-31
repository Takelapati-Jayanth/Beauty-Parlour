from django.urls import path,include
from .import views
urlpatterns=[
    path('addexpense/',views.AddExpense.as_view(),name='addexpenseurl'),
    path('expensehistory/',views.ViewExpense.as_view(),name='expensehistoryurl')
]