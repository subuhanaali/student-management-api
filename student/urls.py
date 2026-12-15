from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

from .views import (RegisterView,StudentListCreateView,StudentRetrieveUpdateDestroyView)

urlpatterns = [
    path('register/', RegisterView.as_view()),
    path('login/', obtain_auth_token),
    path('students/', StudentListCreateView.as_view()),
    path('students/<int:id>/', StudentRetrieveUpdateDestroyView.as_view()),
]
