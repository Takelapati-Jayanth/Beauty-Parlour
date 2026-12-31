from django.urls import path
from .import views
urlpatterns=[
    path('login/',views.UserLogin.as_view(),name='loginurl'),
    path('logout/',views.UserLogOut.as_view(),name='logouturl')
]