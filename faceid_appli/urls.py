from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.UserRegisterView.as_view(), name='register'),
    path('users/', views.UserListView.as_view(), name='users'),
    path('recognize/', views.RecognitionView.as_view(), name='recognize'),
    path('logs/', views.RecognitionLogListView.as_view(), name='logs'),
]