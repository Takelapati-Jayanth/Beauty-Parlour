from django.urls import path,include
from .import views
urlpatterns=[
    path('add-service/',views.AddService.as_view(),name='addserviceurl'),
    path('service-history/',views.ServiceHistoryView.as_view(),name='servicehistoryurl')
]